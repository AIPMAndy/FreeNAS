"use strict";
const input = document.getElementById("search");
const results = document.getElementById("results");
const root = document.body.dataset.root || "";
let indexPromise;
let generation = 0;
if (input && results) {
  input.addEventListener("input", async () => {
    const seq = ++generation;
    const q = input.value.trim().toLowerCase();
    results.replaceChildren();
    if (!q) return;
    try {
      if (!indexPromise) indexPromise = fetch(root + "search-index.json").then(r => {
        if (!r.ok) throw new Error("index unavailable");
        return r.json();
      }).catch(e => { indexPromise = null; throw e; });
      const items = await indexPromise;
      if (seq !== generation) return;
      const words = q.split(/\s+/).filter(Boolean);
      const hits = items.map(x => {
        const title = x.title.toLowerCase(), text = x.text.toLowerCase();
        return {x, score: words.every(w => title.includes(w) || text.includes(w)) ? words.reduce((n,w)=>n+(title.includes(w)?5:1),0) : 0};
      }).filter(x=>x.score>0).sort((a,b)=>b.score-a.score).slice(0,12);
      if (!hits.length) results.textContent = "没有匹配内容。试试更短的关键词。";
      for (const hit of hits) {
        const a = document.createElement("a");
        a.href = root + hit.x.url;
        a.textContent = hit.x.title;
        results.append(a);
      }
    } catch (e) {
      if (seq === generation) results.textContent = "搜索索引暂不可用，请使用知识地图。";
    }
  });
}
document.querySelectorAll("[data-copy]").forEach(button => {
  button.addEventListener("click", async () => {
    const status = document.getElementById("copy-status");
    try {
      await navigator.clipboard.writeText(button.dataset.copy);
      const original = button.textContent;
      button.textContent = "已复制 AIPMAndy";
      if (status) status.textContent = "微信号已复制，请在微信中搜索。";
      setTimeout(()=>{button.textContent=original;},2500);
    } catch {
      if (status) status.textContent = "请手动复制微信号 AIPMAndy。";
      window.alert("请手动复制微信号：AIPMAndy");
    }
  });
});
