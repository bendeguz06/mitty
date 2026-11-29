// Parse completed fences and the open fence at the end of a streaming message.
export function fences(text) {
  const blocks = [];
  let current = null;
  for (const line of text.split(/\r?\n/)) {
    if (current) {
      if (/^\s*```\s*$/.test(line)) current = null;
      else current.lines.push(line);
    } else {
      const match = line.match(/^\s*```([\w-]*)\s*$/);
      if (match) {
        current = {lang:match[1].toLowerCase(), lines:[]};
        blocks.push(current);
      }
    }
  }
  return blocks;
}

function element(parent, tag, text, className) {
  const node = document.createElement(tag);
  node.textContent = text;
  if (className) node.className = className;
  parent.append(node);
  return node;
}
function card(root, agent, label) {
  const box = element(root, "article", "", "response");
  element(box, "h2", agent.name);
  element(box, "small", label);
  return box;
}
export function renderLean(root, agents) {
  root.replaceChildren();
  for (const agent of agents.values()) {
    for (const block of fences(agent.body).filter(b => ["lean","lean4"].includes(b.lang))) {
      const box = card(root, agent, "Lean draft · unchecked");
      element(box, "pre", block.lines.join("\n"), "code");
    }
    for (const check of agent.checks.values()) {
      const box = card(root, agent, "Part " + check.part + " · step " + check.checkpoint + " · " + check.status);
      element(box, "pre", check.source, "code");
      if (check.diagnostic) element(box, "pre", check.diagnostic, "error");
    }
    for (const record of agent.records.filter(r => !r.source)) {
      const box = card(root, agent, record.status);
      element(box, "p", record.reason || record.diagnostic || "Certificate unavailable.");
    }
  }
  if (!root.childElementCount) element(root, "p", "Lean drafts and kernel checkpoints appear here as agents work.", "empty");
}

export function proposedNodes(text) {
  const nodes = [], known = new Set();
  for (const block of fences(text).filter(b => b.lang === "mitty-graph")) {
    for (const line of block.lines) {
      let n;
      try { n = JSON.parse(line); } catch { continue; } // May be an incomplete streaming line.
      if (!n || !["id","rule","claim","approach"].every(k => typeof n[k] === "string" && n[k].trim()) ||
          known.has(n.id) || !Array.isArray(n.parents) || !n.parents.every(p => known.has(p))) continue;
      nodes.push(n);
      known.add(n.id);
    }
  }
  return nodes;
}
function svg(parent, tag, attrs, text) {
  const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [key,value] of Object.entries(attrs)) node.setAttribute(key, value);
  if (text !== undefined) node.textContent = text;
  parent.append(node);
  return node;
}
function clip(text, n) { return text.length > n ? text.slice(0, n-1) + "…" : text; }

function draw(box, nodes) {
  const scroll = element(box, "div", "", "graph-scroll");
  const canvas = svg(scroll, "svg", {role:"img", "aria-label":"Proof steps connected from premises to conclusions"});
  const positions = new Map(), counts = [];
  for (const node of nodes) {
    let depth = 0;
    for (const id of node.parents) depth = Math.max(depth, positions.get(id).depth + 1);
    const index = counts[depth] || 0;
    counts[depth] = index + 1;
    positions.set(node.id, {depth, x:12 + depth*240, y:12 + index*96});
  }
  canvas.setAttribute("width", counts.length*240);
  canvas.setAttribute("height", Math.max(...counts)*96 + 8);
  for (const node of nodes) {
    const {x,y} = positions.get(node.id);
    for (const parent of new Set(node.parents)) {
      const from = positions.get(parent);
      const x1 = from.x+208, y1 = from.y+36, mid = (x+x1)/2;
      svg(canvas, "path", {d:`M ${x1} ${y1} C ${mid} ${y1}, ${mid} ${y+36}, ${x} ${y+36}`, class:"edge"});
    }
  }
  for (const node of nodes) {
    const {x,y} = positions.get(node.id);
    const group = svg(canvas, "g", {});
    svg(group, "title", {}, node.rule + " · " + node.claim);
    svg(group, "rect", {x,y,width:208,height:72,rx:9,class:"proof-node"});
    svg(group, "text", {x:x+12,y:y+18,class:"node-meta"}, clip(node.part == null ? node.approach : "Part " + node.part + " · " + node.approach,27));
    svg(group, "text", {x:x+12,y:y+40,class:"node-rule"}, clip(node.rule,23));
    svg(group, "text", {x:x+12,y:y+59,class:"node-claim"}, clip(node.claim,24));
  }
  const details = element(box, "details", "");
  element(details, "summary", "Step details");
  const list = element(details, "ol", "");
  for (const n of nodes) element(list, "li", `${n.id} · ${n.rule} · ${n.claim}` +
    (n.parents.length ? " (from " + n.parents.join(", ") + ")" : ""));
}
export function renderGraph(root, agents) {
  root.replaceChildren();
  for (const agent of agents.values()) {
    const proposed = proposedNodes(agent.body);
    if (proposed.length) draw(card(root, agent, "Proposed approaches"), proposed);
    for (const r of agent.records) {
      if (!r.steps?.length) continue;
      const nodes = Object.entries(r.hypotheses || {}).map(([id,claim]) =>
        ({id,claim,rule:"Hypothesis",approach:"Part " + r.part,parents:[]}));
      const ids = new Set(nodes.map(n => n.id));
      for (const step of r.steps) {
        const id = "s" + step.step;
        nodes.push({id, claim:step.claim, rule:String(step.rule), approach:"Part " + r.part,
          parents:step.apply.filter(ref => ids.has(ref))});
        ids.add(id);
      }
      draw(card(root, agent, "Certificate · " + r.status), nodes);
    }
  }
  if (!root.childElementCount) element(root, "p", "Reported approaches and their dependencies appear here during a run.", "empty");
}
