"use strict";

(() => {
  const root = document.body.dataset.root || "";
  const toastEl = document.getElementById("fn-toast");
  let toastTimer = null;

  function showToast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toastEl.hidden = true;
    }, 2400);
  }

  // 1. Mobile sidebar default collapse so hero/content is immediately visible
  const navDetails = document.getElementById("fn-nav-details");
  if (navDetails && window.matchMedia("(max-width: 860px)").matches) {
    navDetails.open = false;
  }

  // Keep active sidebar link visible on desktop
  const currentNav = document.querySelector('.sidebar a[aria-current="page"]');
  if (currentNav && !window.matchMedia("(max-width: 860px)").matches) {
    currentNav.scrollIntoView({ block: "nearest" });
  }

  // 2. Theme Toggle (light / dark)
  const themeBtn = document.getElementById("fn-theme-toggle");
  function syncThemeBtn() {
    if (!themeBtn) return;
    const dark = document.documentElement.dataset.theme === "dark";
    themeBtn.innerHTML = dark ? '<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M4.9 4.9l1.4 1.4m11.4 11.4 1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/></svg>' : '<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20.5 14A9 9 0 0 1 10 3.5 8.8 8.8 0 1 0 20.5 14Z"/></svg>';
    themeBtn.setAttribute("aria-label", dark ? "切换到浅色模式" : "切换到深色模式");
    themeBtn.title = dark ? "切换到浅色模式" : "切换到深色模式";
  }
  syncThemeBtn();
  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
      document.documentElement.dataset.theme = next;
      try {
        localStorage.setItem("freenas-theme", next);
      } catch {}
      syncThemeBtn();
    });
  }

  // 3. Enhanced Instant Full-Text Search with Snippets & Keyboard Navigation
  const input = document.getElementById("fn-search");
  const clearBtn = document.getElementById("fn-search-clear");
  const results = document.getElementById("fn-results");
  let indexPromise = null;
  let generation = 0;
  let activeHit = -1;

  function makeHighlightedSnippet(text, words) {
    const lower = text.toLowerCase();
    let firstPos = -1;
    for (const w of words) {
      const idx = lower.indexOf(w);
      if (idx !== -1 && (firstPos === -1 || idx < firstPos)) firstPos = idx;
    }
    const start = Math.max(0, (firstPos === -1 ? 0 : firstPos) - 32);
    const end = Math.min(text.length, start + 115);
    let slice = text.slice(start, end);
    if (start > 0) slice = "…" + slice;
    if (end < text.length) slice = slice + "…";

    const frag = document.createDocumentFragment();
    const escaped = words
      .map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"))
      .filter(Boolean);
    if (!escaped.length) {
      frag.textContent = slice;
      return frag;
    }
    const re = new RegExp("(" + escaped.join("|") + ")", "ig");
    const parts = slice.split(re);
    for (let i = 0; i < parts.length; i++) {
      if (!parts[i]) continue;
      if (i % 2 === 1) {
        const m = document.createElement("mark");
        m.textContent = parts[i];
        frag.append(m);
      } else {
        frag.append(document.createTextNode(parts[i]));
      }
    }
    return frag;
  }

  document.addEventListener("languagechange", () => { if (input?.value) runSearch(); });
  function updateActiveHit() {
    if (!results) return;
    const links = results.querySelectorAll(".search-hit");
    links.forEach((el, idx) => {
      el.classList.toggle("is-active", idx === activeHit);
      if (idx === activeHit) el.setAttribute("aria-current", "true");
      else el.removeAttribute("aria-current");
    });
    links[activeHit]?.scrollIntoView({block:"nearest", behavior:"instant"});
  }

  async function runSearch() {
    if (!input || !results) return;
    const seq = ++generation;
    const q = input.value.trim().toLowerCase();
    if (clearBtn) clearBtn.hidden = !q;
    results.replaceChildren();
    activeHit = -1;
    if (!q) return;
    const pending = setTimeout(() => {
      if (seq !== generation) return;
      const note = document.createElement("div");
      note.className = "search-meta";
      note.textContent = "正在读取搜索索引…";
      results.append(note);
    }, 180);

    try {
      if (!indexPromise) {
        indexPromise = fetch(root + "search-index.json")
          .then((r) => {
            if (!r.ok) throw new Error("index unavailable");
            return r.json();
          })
          .then(items => {
            if (!Array.isArray(items)) throw new Error("Invalid search index");
            return items;
          })
          .catch((e) => {
            indexPromise = null;
            throw e;
          });
      }
      const items = await indexPromise;
      if (seq !== generation) return;
      results.replaceChildren();
      const words = q.split(/\s+/).filter(Boolean);
      const hits = items
        .map((x) => {
          const title = [x.title, x.enTitle, x.enSummary].join(" ").toLowerCase();
          const text = x.text.toLowerCase();
          if (!words.every((w) => title.includes(w) || text.includes(w))) return { x, score: 0 };
          let score = words.reduce((n, w) => n + (title.includes(w) ? 6 : 1), 0);
          if (title.includes(q)) score += 8;
          else if (text.includes(q)) score += 3;
          return { x, score };
        })
        .filter((h) => h.score > 0)
        .sort((a, b) => b.score - a.score)
        .slice(0, 12);

      const meta = document.createElement("div");
      meta.className = "search-meta";
      if (!hits.length) {
        meta.textContent = "没有找到匹配文档，试试更短的关键词（如 SMB、极空间、备份、Agent）。";
        results.append(meta);
        return;
      }
      meta.textContent = `找到 ${hits.length} 条相关结果（↑↓ 选择，Enter 打开）`;
      results.append(meta);

      for (const hit of hits) {
        const a = document.createElement("a");
        a.className = "search-hit";
        a.href = root + hit.x.url;

        const top = document.createElement("div");
        top.className = "search-hit-top";
        const titleSpan = document.createElement("span");
        titleSpan.className = "search-hit-title";
        titleSpan.textContent = hit.x.title;
        top.append(titleSpan);

        if (hit.x.category) {
          const cat = document.createElement("span");
          cat.className = "search-hit-cat";
          cat.textContent = hit.x.category;
          top.append(cat);
        }

        const snippet = document.createElement("p");
        snippet.className = "search-hit-snippet";
        snippet.append(makeHighlightedSnippet(document.documentElement.lang === "en" ? hit.x.enSummary || hit.x.text : hit.x.text, words));

        a.append(top, snippet);
        results.append(a);
      }
    } catch {
      if (seq === generation) {
        const err = document.createElement("div");
        err.className = "search-meta";
        err.textContent = "暂时无法搜索。请展开知识地图浏览，或重新输入关键词再试。";
        results.replaceChildren(err);
      }
    } finally {
      clearTimeout(pending);
    }
  }

  if (input && results) {
    input.addEventListener("input", runSearch);
    input.addEventListener("keydown", (e) => {
      const links = results.querySelectorAll(".search-hit");
      if (e.key === "Escape") {
        input.value = "";
        runSearch();
        input.blur();
      } else if (e.key === "ArrowDown" && links.length) {
        e.preventDefault();
        activeHit = (activeHit + 1) % links.length;
        updateActiveHit();
      } else if (e.key === "ArrowUp" && links.length) {
        e.preventDefault();
        activeHit = activeHit <= 0 ? links.length - 1 : activeHit - 1;
        updateActiveHit();
      } else if (e.key === "Enter" && links.length) {
        const target = links[activeHit >= 0 ? activeHit : 0];
        if (target) {
          e.preventDefault();
          window.location.href = target.href;
        }
      }
    });
  }

  if (clearBtn && input) {
    clearBtn.addEventListener("click", () => {
      input.value = "";
      runSearch();
      input.focus();
    });
  }

  document.addEventListener("keydown", (e) => {
    if (!input) return;
    const tag = (document.activeElement && document.activeElement.tagName) || "";
    const inField = tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT";
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      input.focus();
      input.select();
    } else if (e.key === "/" && !inField && !e.metaKey && !e.ctrlKey && !e.altKey) {
      e.preventDefault();
      input.focus();
    }
  });

  // A narrow layout can turn a table into a horizontal scroll area.
  const tableSize = new ResizeObserver(entries => {
    for (const { target } of entries) {
      if (target.scrollWidth > target.clientWidth) target.tabIndex = 0;
      else target.removeAttribute('tabindex');
    }
  });
  document.querySelectorAll('.doc-article table').forEach(table => tableSize.observe(table));

  // 4. Copy Code Buttons on all <pre> blocks
  document.querySelectorAll("article pre").forEach((pre) => {
    pre.tabIndex = 0;
    const wrap = document.createElement("div");
    wrap.className = "code-wrap";
    pre.parentNode.insertBefore(wrap, pre);
    wrap.append(pre);

    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "code-copy";
    btn.textContent = "复制";
    btn.addEventListener("click", async () => {
      const code = pre.textContent || "";
      try {
        await navigator.clipboard.writeText(code);
        btn.textContent = "已复制 ✓";
        showToast("代码已复制到剪贴板");
        setTimeout(() => {
          btn.textContent = "复制";
        }, 2000);
      } catch {
        const selection = window.getSelection();
        const range = document.createRange();
        range.selectNodeContents(pre);
        selection.removeAllRanges();
        selection.addRange(range);
        showToast("代码已选中，请使用浏览器的复制功能。");
      }
    });
    wrap.append(btn);
  });

  // 5. Copy WeChat: stable buttons, selectable text and non-modal feedback.
  let copyGeneration = 0;
  document.querySelectorAll("[data-copy]").forEach((button) => {
    button.addEventListener("click", async () => {
      const seq = ++copyGeneration;
      const value = button.dataset.copy;
      const status = document.getElementById("fn-copy-status");
      let message;
      try {
        await navigator.clipboard.writeText(value);
        message = `已复制微信号 ${value}`;
      } catch {
        message = `复制失败，请手动选中微信号 ${value} 复制`;
      }
      if (seq !== copyGeneration) return;
      if (status) status.textContent = message;
      showToast(message);
    });
  });

  // 6. Scroll Progress, Back-to-Top, and TOC Scroll-Spy
  const progress = document.getElementById("fn-progress");
  const backtop = document.getElementById("fn-backtop");
  const tocLinks = Array.from(document.querySelectorAll("#fn-toc-list a"));
  const tocTargets = tocLinks
    .map((a) => {
      const id = decodeURIComponent((a.getAttribute("href") || "").slice(1));
      const el = id ? document.getElementById(id) : null;
      return el ? { a, el } : null;
    })
    .filter(Boolean);

  function onScroll() {
    const doc = document.documentElement;
    const max = doc.scrollHeight - doc.clientHeight;
    if (progress) {
      progress.style.width = max > 0 ? Math.min(100, (window.scrollY / max) * 100) + "%" : "0%";
    }
    if (backtop) {
      backtop.hidden = window.scrollY < 420;
    }
    if (tocTargets.length) {
      let current = tocTargets[0];
      const offset = 125;
      for (const item of tocTargets) {
        if (item.el.getBoundingClientRect().top <= offset) {
          current = item;
        }
      }
      tocLinks.forEach((a) => a.classList.toggle("active", a === current.a));
    }
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  if (backtop) {
    backtop.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" });
    });
  }
})();
