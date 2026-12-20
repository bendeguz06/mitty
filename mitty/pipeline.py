"""The unattended orchestrator: screen, solving rounds with a critic, then five reviews of one draft.

Each decision is cached against its exact evidence. ORCHESTRATOR.md describes the same loop for a session."""
import json
import re
import sqlite3
from contextlib import closing
from pathlib import Path

from . import evidence, identities, premises, publication, research, tasks, tiers
from .budget import Limited, Paused, solve_reserve
from .kernel import digest

SUCCESS = {"SOLVED_INFORMAL", "SOLVED_FORMAL", "PARTIAL"}
REJECT = {"KNOWN_RESULT", "ALREADY_SOLVED", "AMBIGUOUS", "STALLED", "REJECTED"}
ROLES = {"explore": "solver", "screen": "lit-checker", "recheck": "lit-checker", "lean": "formalizer",
         "lean-fidelity": "verifier", "solve": "solver", "critic": "critic"}
SIZES = {"bare": 1, "small": 2, "stark": 3}  # solvers per round, in escalation order
FULL_LADDER = 1 + sum(n + 1 for n in SIZES.values()) + len(tasks.REVIEWS)


def save(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text)
    tmp.replace(path)


def write_json(path, obj):
    save(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def context_notes(problem):
    notes = {}
    for name in ("lit_check.md", "lemmas.md", "probe.md", "compute/report.md"):
        path = problem / name
        if path.is_file():
            notes[name] = path.read_text()[:1200]
    return notes


class Pipeline:
    def __init__(self, ledger, budget, original):
        self.ledger, self.budget = ledger, budget
        self.slug = budget.slug
        self.problem = Path(ledger.ROOT) / "problems" / self.slug
        self.artifacts = self.problem / "workers"
        self.statement = original
        self.record = ledger.load()[self.slug]
        self.policy = tiers.load(ledger.ROOT)
        budget.estimates = tiers.estimates(self.policy)
        self.raw = (self.problem / "statement.md").read_text()
        self.reviews = {}
        self.objection = ""  # a concrete fault found by a reviewer of the current draft
        self.settings = {}
        self.logged = {d.get("call_id") for d in self.record.get("dispatches", [])}

    def change(self, status, **fields):
        self.ledger.upsert({"slug": self.slug, "status": status, **fields})
        self.budget.progress(status, fields.get("note", "")[:160])
        return status

    def ask(self, stage, context, **options):
        role = ROLES.get(stage) or ROLES.get(stage.split("-")[0], "verifier")
        call, answer, effort = self.dispatch(stage, role, tasks.contract(stage, context), options)
        row = self.budget.db.execute("SELECT * FROM calls WHERE id=?", (call,)).fetchone()
        self.settings[stage] = (row["model"], effort)
        if call not in self.logged:
            self.ledger.upsert({"slug": self.slug, "call_id": call, "agent": role,
                                "pass": stage, "model_used": row["model"], "reasoning_effort": effort,
                                "tokens_in": row["input"], "tokens_out": row["output"],
                                "verdict": answer["verdict"]})
            self.logged.add(call)
        self.last_call = call
        artifact = {"call_id": call, "input_hash": digest(context), **answer}
        write_json(self.artifacts / f"{stage}.json", artifact)
        if stage in tasks.REVIEWS:
            self.reviews[stage] = digest(artifact)
        return answer

    def dispatch(self, stage, role, contract, options):
        """Run one turn. If a subscription is used up, the next backend in the order takes the same turn."""
        budget, limits = self.budget, []
        workers = list(dict.fromkeys(  # an override can pin a pass to one backend
            tiers.settings(self.policy, stage, role, name, budget.model if name == budget.backend else None)
            for name in budget.order))
        # A review is cached by model, so look for one that any listed backend has finished.
        cached = {key: options[key] for key in ("web", "thread") if key in options}
        done = [w for w in workers if budget.saved(stage, *contract[:2], effort=w[2], model=w[1], **cached)[1]]
        for backend, model, effort in done[:1] or workers:
            try:
                return *budget.ask(stage, *contract, effort=effort, model=model, backend=backend, **options), effort
            except Limited as exc:
                limits.append(f"{backend}: {exc}")
                if len(workers) > 1:
                    budget.order.append(budget.order.pop(0))
                if len(limits) < len(workers):
                    budget.progress(stage, f"{limits[-1]} Continuing on {budget.order[0]}.")
        other = "" if len(budget.order) > 1 else ", or now with another --backend"
        raise Paused(f"Usage limit reached. {' '.join(limits)} Finished turns are saved. "
                     f"Resume after the reset{other}.")

    def solver_thread(self):
        if self.budget.order != ["codex"]:
            return None  # only Codex keeps threads, so the caller resends the context
        row = self.budget.db.execute("SELECT thread FROM sessions WHERE call_id=?", (self.last_call,)).fetchone()
        return row[0] if row else None

    def unfinished(self):
        """The candidate came from a solving round, so a resume can replay the rounds from the cache."""
        tex = (self.artifacts / "candidate.tex").read_text()
        return any(path.read_text() == tex for path in self.artifacts.glob("attempt-*.tex"))

    def draft(self, tex, results):
        fingerprint = digest([self.raw, tex])
        write_json(self.artifacts / "candidate-checks.json",
                   {"fingerprint": fingerprint, "identities": list(results)})
        save(self.artifacts / "candidate.tex", tex)
        return self.change("UNVERIFIED", note="Draft saved for independent review " + fingerprint)

    def explore(self, context, continuing):
        # A single combined search/solve turn. Only a later explicit resume can refine it.
        answer = self.ask("explore", context, web=True, persistent=True)
        if answer["verdict"] == "KNOWN":
            return self.change("ALREADY_SOLVED", citation="\n".join(answer["sources"]), note=answer["report"])
        if answer["verdict"] == "UNCERTAIN":
            return self.change("AMBIGUOUS", note=answer["report"])
        if answer["verdict"] == "PROGRESS" and continuing and self.budget.invocation.remaining:
            thread = self.solver_thread()
            followup = {"next": "Continue the same problem. Address the remaining obstacle."}
            if not thread:
                followup.update(context, previous=answer["report"], lemmas=answer["lemmas"])
            answer = self.ask("solve-2", followup, persistent=True, thread=thread)
        if answer["verdict"] == "PROOF":
            checks = identities.check(answer["identities"])
            write_json(self.artifacts / "explore-checks.json", checks)
            if all(v == "identity" for v in checks.values()):
                return self.draft(answer["manuscript"], checks)
            return self.change("STALLED", note="Failed algebra checks in workers/explore-checks.json")
        if answer["verdict"] == "PROGRESS":
            self.budget.progress("progress", answer["report"][:160])
            return "PROGRESS"
        return self.change("STALLED", note=answer["report"])

    def run(self, hints="", economical=False, continuing=False, size=None):
        prior = self.ledger.prior(self.slug)
        if prior:
            return self.change(prior["status"], citation=prior["citation"],
                               note="Reused cited verdict from " + prior["slug"])
        context = {"original": self.statement}
        if hints:
            context["local_evidence"] = hints
        chosen = self.problem / "direction.md"
        chosen = chosen.read_text()[-4000:].strip() if chosen.is_file() else ""
        if economical:
            if chosen:
                context["direction"] = chosen
            return self.explore(context, continuing)
        screen = self.ask("screen", context, web=True)
        if screen["verdict"] == "KNOWN":
            return self.change("ALREADY_SOLVED", citation="\n".join(screen["sources"]), note=screen["report"])
        if screen["verdict"] == "UNCERTAIN":
            return self.change("AMBIGUOUS", note=screen["report"])
        checks = identities.check(screen["identities"])
        write_json(self.artifacts / "experiments.json", checks)
        context.update(literature=screen["report"], sources=screen["sources"], experiments=checks,
                       local_notes=context_notes(self.problem))
        if self.record.get("residual"):
            context["residual"] = self.record["residual"]
        return self.solve(context, screen["directions"], chosen, size)

    def solve(self, context, ideas, chosen, size):
        """Escalate bare, small, stark. The human's direction leads each round and other ideas fill it."""
        saved = self.artifacts / "rounds.json"
        size = size or (json.loads(saved.read_text())[0]["round"] if saved.is_file() else "bare")
        rounds, feedback, used = [], "", 0
        for size in list(SIZES)[list(SIZES).index(size):]:
            drafts, checks, lemmas, obstacles = {}, {}, [], []
            for n in range(1, SIZES[size] + 1):
                if chosen and n == 1:
                    direction, source = chosen, "human"
                else:
                    direction, source = (ideas[used % len(ideas)], "orchestrator") if ideas else ("", "solver")
                    used += 1
                answer = self.ask(f"solve-{size}-{n}", {**context, **({"direction": direction} if direction else {})},
                                  reserve=0 if size == "bare" else solve_reserve())
                report = answer["report"]
                if answer["verdict"] == "PROOF":
                    tex = answer["manuscript"]
                    save(self.artifacts / f"attempt-{size}-{n}.tex", tex)
                    results = identities.check(answer["identities"])
                    write_json(self.artifacts / f"checks-{size}-{n}.json", results)
                    failed = {k: v for k, v in results.items() if v != "identity"}
                    if failed:
                        report = "Failed local identities: " + json.dumps(failed)
                    else:
                        drafts[str(n)], checks[str(n)] = tex, results
                rounds.append({"round": size, "solver": n, "direction": direction, "chosen_by": source,
                               "verdict": answer["verdict"], "report": report})
                write_json(saved, rounds)
                lemmas += answer["lemmas"]
                if str(n) not in drafts:
                    obstacles.append(report)
            if drafts:
                critique = self.ask(f"critic-{size}", {"original": context["original"], "drafts": drafts})
                rounds.append({"round": size, "critic": critique["verdict"], "draft": critique["draft"],
                               "report": critique["report"], "directions": critique["directions"]})
                write_json(saved, rounds)
                if critique["verdict"] == "SOUND":
                    outcome = self.verify(drafts[critique["draft"]], checks[critique["draft"]])
                    if not self.objection:
                        return outcome
                    obstacles.append("Independent review objection. " + self.objection)
                else:
                    obstacles.append(critique["report"])
                if critique["directions"]:
                    ideas, used = critique["directions"], 0
            feedback = "\n".join(obstacles)
            context["previous"] = {"lemmas": lemmas, "feedback": feedback}
        return self.change("STALLED", note=feedback)

    def verify(self, tex, checks=None):
        if not tex.strip():
            raise ValueError("Empty manuscript")
        self.objection = ""
        fingerprint = digest([self.raw, tex])
        replay = self.artifacts / "candidate-checks.json"
        if checks is not None:
            write_json(replay, {"fingerprint": fingerprint, "identities": list(checks)})
        elif replay.exists():
            saved = json.loads(replay.read_text())
            if saved["fingerprint"] == fingerprint:
                checks = identities.check(saved["identities"])
                if any(value != "identity" for value in checks.values()):
                    raise Paused("Candidate identity replay failed")
        if self.record["status"] != "UNVERIFIED":
            self.change("UNVERIFIED", note="Candidate saved for review " + fingerprint)
        save(self.artifacts / "candidate.tex", tex)
        pdf = publication.compile_tex(tex)
        context = {"original": self.statement, "manuscript": tex}
        reports = {}
        for stage in tasks.REVIEWS:
            online = stage == "recheck" or (stage == "fidelity" and bool(
                re.search(r"https?://|arxiv|doi:", self.statement, re.I)))
            result = self.ask(stage, context, web=online)
            reports[stage] = result
            verdict = result["verdict"]
            if stage == "recheck" and verdict == "KNOWN":
                return self.change("KNOWN_RESULT", citation="\n".join(result["sources"]), note=result["report"])
            accepted = {"fidelity": ("MATCHES", "PARTIAL"), "recheck": ("NOVEL",)}.get(stage, ("CORRECT",))
            if verdict not in accepted:
                if verdict != "UNCERTAIN":
                    self.objection = f"{stage} {verdict}: {result['report']}"
                return self.change("UNVERIFIED", note=f"{stage} {verdict}: {result['report']}")
        if (digest([self.raw, (self.artifacts / "candidate.tex").read_text()]) != fingerprint
                or (self.problem / "statement.md").read_text() != self.raw):
            raise Paused("Candidate changed during review")
        path = self.problem / "writeup.tex"
        if path.exists() and path.read_text() != tex:
            raise Paused("Existing writeup.tex differs. Review it before replacing it with workers/candidate.tex.")
        save(path, tex)
        if checks:
            write_json(self.problem / "compute" / "identities.json", checks)
        body = [f"# Worker reviews\n\nStatement and manuscript digest `{fingerprint}`"]
        for stage, report in reports.items():
            model, effort = self.settings[stage]
            body.append(f"## {stage} — {report['verdict']}\n\nModel `{model}`, reasoning effort `{effort}`."
                        f"\n\n{report['report']}")
            body.extend(report.get("sources", []))
        save(self.problem / "verification-workers.md", "\n\n".join(body) + "\n")
        full = reports["fidelity"]["verdict"] == "MATCHES"
        status = "SOLVED_INFORMAL" if full else "PARTIAL"
        fields = dict(result_summary=reports["fidelity"]["report"],
                      verification_level="3 independent worker reviews, fidelity and novelty checks",
                      settles_original=full, paper_hash=fingerprint, reviews=self.reviews,
                      report_hash=digest((self.problem / "verification-workers.md").read_text()))
        evidence.check_paper(self.problem, {**self.ledger.load()[self.slug], **fields})
        publication.package(self.problem, status, tex, pdf)
        return self.change(status, **fields)

    def formalize(self, candidate=None):
        if self.record["status"] not in {"SOLVED_INFORMAL", "SOLVED_FORMAL"}:
            raise ValueError("Verify the paper before formalizing it")
        store = self.problem.parents[1] / ".mitty/research.sqlite3"
        with closing(sqlite3.connect(store)) as db:
            research.initialize(db)
            if not db.execute("SELECT 1 FROM targets WHERE id=?", (self.slug,)).fetchone():
                raise ValueError(f"First freeze a reviewed target for {self.slug} using "
                                 "mitty research freeze TARGET.json REVIEW.json (docs/RESEARCH.md)")
            fp, target = research.current(db, self.slug)
            if target["problem"] != self.slug:
                raise ValueError("Expected the whole-problem target")
            directory = self.problem / "lean/workers"
            if not db.execute("SELECT 1 FROM declarations WHERE fingerprint=?", (fp,)).fetchone():
                if candidate:
                    proof = json.loads(candidate.read_text())
                else:
                    offer = premises.context(db, self.slug, fp, limit=5)
                    context = {"offer": offer, "paper": (self.problem / "writeup.tex").read_text()}
                    answer = self.ask("lean", context)
                    if answer["verdict"] != "PROOF":
                        raise Paused(answer["report"])
                    proof = dict(fingerprint=fp, offer=offer["offer"], steps=answer["steps"],
                                 premises=answer["premises"])
                write_json(directory / "candidate.json", proof)
                research.verify(db, self.slug, proof)
            evidence = json.loads(research.declaration(db, fp)["evidence"])
            write_json(directory / "verified.json", evidence)
            return self.change("SOLVED_FORMAL", frozen_fingerprint=fp,
                               verification_level="LEAN KERNEL " + fp)
