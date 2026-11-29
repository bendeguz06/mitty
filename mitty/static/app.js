import {renderLean, renderGraph} from "./views.js";
const el = id => document.getElementById(id);
let providers, config, storageKey;

async function api(path, options) {
  const res = await fetch(path, options);
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || "Mitty could not complete the request.");
  return data;
}
function notice(message, error = false) {
  el("status").textContent = message;
  el("status").classList.toggle("error", error);
}
function summary() {
  const n = config.agents.length;
  el("summary").textContent = n + (n === 1 ? " lab agent" : " lab agents");
}
function agentRow(agent) {
  const row = el("agent-template").content.firstElementChild.cloneNode(true);
  const field = key => row.querySelector('[name="' + key + '"]');
  for (const key of Object.keys(providers)) {
    field("provider").add(new Option(({openai:"OpenAI",anthropic:"Anthropic",deepseek:"DeepSeek"})[key], key));
  }
  for (const key of ["name","provider","model","role"]) field(key).value = agent[key];
  function keyStatus() {
    const info = providers[field("provider").value];
    row.querySelector(".key-state").textContent = info.ready ? "API key configured" : "Missing " + info.env;
  }
  field("provider").onchange = () => {
    field("model").value = providers[field("provider").value].model;
    keyStatus();
  };
  row.querySelector(".remove").onclick = () => row.remove();
  keyStatus();
  el("agents").append(row);
}
el("open").onclick = () => {
  if (!config) return;
  el("agents").replaceChildren();
  config.agents.forEach(agentRow);
  el("policy").value = config.policy;
  el("config-error").textContent = "";
  el("settings").showModal();
};
el("close").onclick = el("cancel").onclick = () => el("settings").close();
el("add").onclick = () => {
  const provider = Object.keys(providers).find(p => providers[p].ready) || "openai";
  agentRow({name:"", role:"reviewer", provider, model:providers[provider].model});
  el("agents").lastElementChild.querySelector("input").focus();
};
el("config").onsubmit = event => {
  event.preventDefault();
  const agents = Array.from(el("agents").children, row =>
    Object.fromEntries(Array.from(row.querySelectorAll("[name]"), input => [input.name, input.value.trim()])));
  const names = new Set(agents.map(a => a.name));
  if (!agents.length || names.size !== agents.length || agents.some(a => Object.values(a).includes(""))) {
    el("config-error").textContent = "Add at least one agent, fill in every field, and give each agent a unique name.";
    return;
  }
  config = {agents, policy:el("policy").value};
  try { localStorage.setItem(storageKey, JSON.stringify(config)); }
  catch { notice("Settings apply to this session. Browser storage is unavailable."); }
  summary();
  el("settings").close();
};
function appendText(parent, tag, text) {
  const node = document.createElement(tag);
  node.textContent = text;
  parent.append(node);
  return node;
}
const agents = new Map();
let view = "prompt", pending = false;
const tabs = Array.from(document.querySelectorAll('[role="tab"]'));
function selectView(tab) {
  view = tab.id.slice(4);
  for (const item of tabs) {
    const selected = item === tab;
    item.tabIndex = selected ? 0 : -1;
    item.setAttribute("aria-selected", selected);
    el(item.getAttribute("aria-controls")).hidden = !selected;
  }
  render();
}
tabs.forEach((tab, i) => {
  tab.onclick = () => selectView(tab);
  tab.onkeydown = event => {
    const next = {ArrowLeft:(i+2)%3, ArrowRight:(i+1)%3, Home:0, End:2}[event.key];
    if (next === undefined) return;
    event.preventDefault();
    tabs[next].focus();
    selectView(tabs[next]);
  };
});
function render() {
  if (view === "lean") return renderLean(el("lean-output"), agents);
  if (view === "graph") return renderGraph(el("graph-output"), agents);
  for (const a of agents.values()) {
    if (!a.card) {
      a.card = appendText(el("results"), "article", "");
      a.card.className = "response";
      appendText(a.card, "h2", a.name);
      a.info = appendText(a.card, "small", "");
      a.output = appendText(a.card, "pre", "");
    }
    a.info.textContent = a.role + " · " + a.status;
    // Machine-readable trace and graph blocks have their own views.
    a.output.textContent = a.body.replace(/^```mitty-(?:graph|trace)[^\n]*\n[\s\S]*?(?:^```[ \t]*(?:\n|$)|(?![\s\S]))/gm, "").trim();
  }
}
function refresh() {
  if (pending) return;
  pending = true;
  requestAnimationFrame(() => { pending = false; render(); });
}
function receive(e) {
  if (e.type === "error") throw new Error(e.message);
  if (e.type === "agent-start") {
    agents.set(e.agent, {name:e.agent, role:e.role, body:"", status:"working", records:[], checks:new Map()});
    notice(e.agent + " is working…");
  }
  const a = agents.get(e.agent);
  if (e.type === "text") a.body += e.text;
  if (e.type === "check") a.checks.set(JSON.stringify([e.part,e.checkpoint,e.source]), e);
  if (e.type === "agent-end") {
    Object.assign(a, {body:e.body, status:e.status, records:e.records});
    for (const r of e.records) {
      if (r.source) a.checks.set(JSON.stringify([r.part,r.checkpoint,r.source]), r);
    }
  }
  refresh();
}
async function streamRun(request) {
  const res = await fetch("/api/run", {method:"POST", headers:{"Content-Type":"application/json"},
    body:JSON.stringify(request)});
  if (!res.ok) throw new Error((await res.json()).error || "Could not start run.");
  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "", completed = false;
  try {
    while (true) {
      const {value, done} = await reader.read();
      buffer += decoder.decode(value, {stream:!done});
      const lines = buffer.split("\n");
      buffer = lines.pop();
      for (const line of lines) {
        if (!line.trim()) continue;
        const event = JSON.parse(line);
        receive(event);
        if (event.type === "done") {
          completed = true;
          notice(event.incomplete ? "Run finished with incomplete responses." : "Run complete.", event.incomplete);
        }
      }
      if (done) break;
    }
    if (!completed) throw new Error("The run connection ended before completion.");
  } finally { reader.releaseLock(); }
}
el("composer").onsubmit = async event => {
  event.preventDefault();
  if (el("submit").disabled || !el("prompt").value.trim()) return;
  el("submit").disabled = true;
  el("open").disabled = true;
  el("prompt").readOnly = true;
  el("results").replaceChildren();
  notice("Running your prompt…");
  try {
    agents.clear();
    await streamRun({...config,prompt:el("prompt").value});
  } catch (err) {
    for (const agent of agents.values()) {
      if (agent.status === "working") agent.status = "connection interrupted";
    }
    refresh();
    notice(err.message, true);
  } finally {
    el("prompt").readOnly = false;
    el("submit").disabled = false;
    el("open").disabled = false;
  }
};
el("prompt").onkeydown = event => {
  if (event.key === "Enter" && (event.ctrlKey || event.metaKey)) {
    event.preventDefault();
    el("composer").requestSubmit();
  }
};
async function init() {
  const data = await api("/api/settings");
  providers = data.providers;
  config = {agents:data.agents, policy:data.policy};
  storageKey = "mitty.lab.v1." + data.scope;
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey));
    if (saved && ["checkpoint","each"].includes(saved.policy) && Array.isArray(saved.agents) &&
        saved.agents.length && saved.agents.every(a => a && Object.hasOwn(providers,a.provider) &&
          ["name","role","model"].every(k => typeof a[k] === "string" && a[k].trim()))) config = saved;
  } catch { /* A fresh session can use the lab defaults. */ }
  summary();
  el("submit").disabled = false;
}
init().catch(err => notice(err.message, true));
