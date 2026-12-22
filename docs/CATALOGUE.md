# The shared catalogue

Labs are separate checkouts of this repository, often running at the same time. The catalogue tells them which problems are known, who is working on what, and which sources have been swept. It lives on the `catalogue` branch, which has no history in common with `main` and is never merged. There is no server.

| Folder | One file per | Written by |
| --- | --- | --- |
| `problems/` | problem, with its sourced statement, N, T and status | `mitty catalogue publish`, which you run |
| `claims/` | problem being worked on, with lab, expiry and outcome | live `hunt` and `resume` runs, or `claim` and `release` |
| `coverage/` | source, with what was read, how far and when | `sweep` before scouting and `cover` after |

## Commands

```sh
mitty catalogue init                      # once per repository, by someone who can push
mitty catalogue publish --dry-run         # then without the flag: share scouted problems
mitty catalogue list                      # ranked by N³ × T, without other labs' work (--all shows it)
mitty catalogue pull                      # add shared problems to this ledger
mitty catalogue claim SLUG                # 72 hours, or --hours N. Repeat to renew
mitty catalogue release SLUG STALLED
mitty catalogue coverage
mitty catalogue sweep open-problem-garden
mitty catalogue cover open-problem-garden --scope 'Graph theory, all pages' --found 12
```

## What happens automatically

Once the branch exists, `hunt` pulls new problems and skips those another lab has claimed or settled. A live hunt or `resume` claims its problem before the first model turn and releases it when the result is settled. A paused or unverified problem stays claimed until the claim expires. Local mode reads but never claims.

- **Two labs cannot win the same claim.** Every write is a push on top of the newest state. If another lab pushed first, Git rejects it and Mitty decides again.
- **Claims are advisory.** If GitHub is unreachable, or this checkout cannot push, Mitty warns and continues. Naming a problem in `resume` overrides another lab's claim.
- **Nothing private is announced.** Only problems already in the catalogue are claimed. A problem you typed in is shared only if you name it in `publish`.
- **Another lab's outcome is a lead, not evidence.** It keeps `hunt` away from the problem and never sets a status in your ledger. Shared statements are untrusted source text.

Each checkout gets a random name in `.mitty/lab`, which you may edit. Commits on the branch use that name and no personal details. Everyone who can read the repository can read the catalogue, and only those who can push to it can write.

Set `MITTY_CATALOGUE=off` to work alone, or `MITTY_CATALOGUE_REMOTE` to a remote name or URL other than `origin`.
