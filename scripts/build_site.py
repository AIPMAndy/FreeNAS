#!/usr/bin/env python3
"""Build static, searchable HTML documentation from public Markdown. No runtime CDN."""
import argparse
import html
import json
import math
import posixpath
import re
import shutil
from pathlib import Path
from urllib.parse import unquote, urlsplit, quote
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
ENGLISH = json.loads((ROOT / "scripts/reader-en.json").read_text(encoding="utf-8"))
REPO = "https://github.com/AIPMAndy/FreeNAS"
SITE = "https://aipmandy.github.io/FreeNAS/"
WEBSITE = "https://metaver.vip/"
COMPANY_SITE = "https://www.a6no1.cn/"
SERVICES = "https://metaver.vip/services"
KB_SITE = "https://kb.metaver.vip/"
CONTACT = "AIPMAndy"
DEFAULT_DESC = "FreeNAS：AI 时代的 NAS 私有数据中心开源实战手册，29 章覆盖选购、存储、备份、Docker、安全、AI Agent 接入与 100 种玩法，AI酋长Andy 维护。"
MD = MarkdownIt("commonmark", {"html": False}).enable("table")
BRAND = re.compile(r"<!-- andy-contact:start -->.*?<!-- andy-contact:end -->", re.S)

RESERVED_IDS = {
    "fn-content",
    "fn-search",
    "fn-search-clear",
    "fn-results",
    "fn-nav-details",
    "fn-toc",
    "fn-toc-list",
    "fn-progress",
    "fn-theme-toggle",
    "fn-backtop",
    "fn-toast",
    "fn-copy-status",
}

def esc(s):
    return html.escape(str(s), quote=True)

def slug(s):
    return re.sub(r"[^\w-]", "", re.sub(r"\s+", "-", s.strip().lower()), flags=re.UNICODE) or "section"

def source_paths():
    paths = [ROOT / x for x in ("README.md", "README.en.md", "CONTRIBUTING.md", "SECURITY.md")]
    paths += sorted((ROOT / "docs").rglob("*.md"))
    paths += sorted((ROOT / "examples").rglob("*.md"))
    return [p.relative_to(ROOT).as_posix() for p in paths if p.is_file()]

def page_path(source):
    return "index.html" if source == "README.md" else str(Path(source).with_suffix(".html")).replace("\\", "/")

def href_from(page, target):
    return posixpath.relpath(target, posixpath.dirname(page) or ".")

def walk(tokens):
    for tok in tokens:
        yield tok
        if tok.children:
            yield from walk(tok.children)

def strip_md(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"~~~.*?~~~", " ", text, flags=re.S)
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"^[#>*\-\s|]+", "", text, flags=re.M)
    text = re.sub(r"[*_~]+", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def extract_description(raw):
    for block in re.split(r"\n\s*\n", raw):
        s = block.strip()
        if not s or s.startswith(("#", "|", "```", "~~~", "---", "<!--")):
            continue
        plain = strip_md(s)
        if len(plain) >= 24:
            return (plain[:138] + "…") if len(plain) > 140 else plain
    return DEFAULT_DESC

def estimate_minutes(raw):
    plain = strip_md(raw)
    cjk = len(re.findall(r"[\u4e00-\u9fff]", plain))
    words = len(re.findall(r"[A-Za-z0-9_]+", plain))
    mins = math.ceil((cjk / 420.0) + (words / 220.0))
    return max(1, mins)

def page_category(source):
    if source == "README.md":
        return "总览"
    if "/platforms/" in source:
        return "品牌专项"
    if source.startswith("docs/"):
        return "核心章节"
    if source.startswith("examples/"):
        return "配置示例"
    return "项目说明"

def parse(source):
    raw = BRAND.sub("", (ROOT / source).read_text(encoding="utf-8"))
    tokens = MD.parse(raw)
    ids = set(RESERVED_IDS)
    title = source
    headings = []
    for i, tok in enumerate(tokens):
        if tok.type == "heading_open":
            name = tokens[i + 1].content
            stem = slug(name)
            ident = stem
            n = 1
            while ident in ids:
                ident = stem + "-" + str(n)
                n += 1
            ids.add(ident)
            tok.attrSet("id", ident)
            if tok.tag == "h1" and title == source:
                title = name
            elif tok.tag in ("h2", "h3"):
                headings.append({"level": int(tok.tag[1]), "id": ident, "text": name})
    return {
        "raw": raw,
        "plain": strip_md(raw),
        "tokens": tokens,
        "title": title,
        "ids": ids,
        "headings": headings,
        "description": extract_description(raw),
        "minutes": estimate_minutes(raw),
        "category": page_category(source),
    }

def resolve_links(source, entry, pages, errors):
    page = page_path(source)
    for tok in walk(entry["tokens"]):
        if tok.type not in ("link_open", "image"):
            continue
        key = "href" if tok.type == "link_open" else "src"
        raw = tok.attrGet(key)
        if not raw:
            continue
        u = urlsplit(raw)
        if u.scheme or u.netloc:
            if u.scheme not in ("http", "https", "mailto"):
                errors.append((source, raw, "unsupported URL scheme"))
            continue
        if not u.path:
            if u.fragment and unquote(u.fragment) not in entry["ids"]:
                errors.append((source, raw, "missing anchor"))
            continue
        rel = posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(u.path)))
        if u.path.startswith("/") or rel.startswith("../") or rel == "..":
            errors.append((source, raw, "path escapes repository"))
            continue
        if rel in pages:
            dest = href_from(page, page_path(rel))
            if u.fragment and unquote(u.fragment) not in pages[rel]["ids"]:
                errors.append((source, raw, "missing anchor"))
        elif (ROOT / rel).is_file():
            dest = REPO + "/blob/main/" + quote(rel, safe="/")
        elif (ROOT / rel / "README.md").is_file() and rel + "/README.md" in pages:
            dest = href_from(page, page_path(rel + "/README.md"))
        elif (ROOT / rel).is_dir():
            dest = REPO + "/tree/main/" + quote(rel, safe="/")
        else:
            errors.append((source, raw, "missing file"))
            continue
        if u.query:
            dest += "?" + u.query
        if u.fragment:
            dest += "#" + u.fragment
        tok.attrSet(key, dest)

def ordered_reading_list(pages):
    chapters = sorted(p for p in pages if p.startswith("docs/") and "/platforms/" not in p)
    platforms = []
    if "docs/platforms/README.md" in pages:
        platforms.append("docs/platforms/README.md")
    platforms += sorted(p for p in pages if "/platforms/" in p and p != "docs/platforms/README.md")
    extras = sorted(p for p in pages if p.startswith("examples/"))
    meta = [p for p in ("README.en.md", "CONTRIBUTING.md", "SECURITY.md") if p in pages]
    seq = ["README.md"] + chapters + platforms + extras + meta
    return [p for p in seq if p in pages]

def nav(page, pages):
    groups = [
        ("快速开始", ["README.md", "docs/27-seven-day-playbook.md", "docs/25-100-nas-plays.md", "docs/26-zspace-agent-skill.md"]),
        ("全部章节", sorted(p for p in pages if p.startswith("docs/") and "/platforms/" not in p)),
        ("品牌专项", sorted(p for p in pages if "/platforms/" in p)),
        ("模板与项目", sorted(p for p in pages if p.startswith("examples/") or p in ("README.en.md", "CONTRIBUTING.md", "SECURITY.md"))),
    ]
    output = []
    for title, paths in groups:
        valid = [p for p in paths if p in pages]
        if not valid:
            continue
        output.append('<div class="nav-group"><h2>' + esc(title) + '</h2><ul>')
        for path in valid:
            url = href_from(page, page_path(path))
            current = ' aria-current="page"' if page == page_path(path) else ""
            label = "首页总览" if path == "README.md" else pages[path]["title"]
            output.append('<li><a href="' + esc(url) + '"' + current + '>' + esc(label) + '</a></li>')
        output.append("</ul></div>")
    return "".join(output)

def render_toc(entry):
    headings = [h for h in entry["headings"] if h["level"] in (2, 3)]
    if len(headings) < 2:
        return ""
    items = []
    for h in headings[:40]:
        cls = "toc-h3" if h["level"] == 3 else "toc-h2"
        items.append(f'<li class="{cls}"><a href="#{esc(h["id"])}">{esc(h["text"])}</a></li>')
    return (
        '<aside class="toc-rail" id="fn-toc" aria-label="本页目录">'
        '<div class="toc-inner"><h2>本页目录</h2><ul id="fn-toc-list">'
        + "".join(items)
        + "</ul></div></aside>"
    )

def render_pager(source, page, pages, order):
    if source not in order:
        return ""
    idx = order.index(source)
    prev_p = order[idx - 1] if idx > 0 else None
    next_p = order[idx + 1] if idx + 1 < len(order) else None
    if not prev_p and not next_p:
        return ""
    parts = ['<nav class="pager" aria-label="上下篇导航">']
    if prev_p:
        url = href_from(page, page_path(prev_p))
        label = "首页总览" if prev_p == "README.md" else pages[prev_p]["title"]
        parts.append(f'<a class="pager-card prev" href="{esc(url)}"><span class="pager-kicker">← 上一篇</span><strong>{esc(label)}</strong></a>')
    else:
        parts.append('<span></span>')
    if next_p:
        url = href_from(page, page_path(next_p))
        label = pages[next_p]["title"]
        parts.append(f'<a class="pager-card next" href="{esc(url)}"><span class="pager-kicker">下一篇 →</span><strong>{esc(label)}</strong></a>')
    parts.append("</nav>")
    return "".join(parts)

def render_hero(pages):
    chapter_count = len([p for p in pages if p.startswith("docs/") and "/platforms/" not in p])
    total_pages = len(pages)
    routes = [
        ("7 天实战路线", "从目录权限、3-2-1 备份、挂载到 AI 只读接入的每日清单", "docs/27-seven-day-playbook.html", "M4 6h16M4 12h16M4 18h10"),
        ("100 种 NAS 玩法", "覆盖家庭影音、开发者归档、AI Agent、自动化与 Homelab", "docs/25-100-nas-plays.html", "M4 5h7v6H4zm9 0h7v6h-7zM4 13h7v6H4zm9 0h7v6h-7z"),
        ("AI Agent & MCP 接入", "让 Codex / Claude Code / WorkBuddy 安全检索并调用 NAS", "docs/08-ai-agent-nas.html", "M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3zm0 9l8-4.5M12 12v9M12 12L4 7.5"),
        ("极空间官方 Skill", "极空间 Z2 Pro 实测、官方 Skill 安装、OAuth 与权限验收", "docs/26-zspace-agent-skill.html", "M12 2l3 7h7l-5.5 4.2L18.5 21 12 16.5 5.5 21l2-7.8L2 9h7l3-7z"),
        ("GitHub + Mac + NAS", "活跃分支放本机 SSD，归档校验放 NAS，拒绝 SMB 写坏仓库", "docs/09-github-mac-nas-workflow.html", "M7 7h10v10H7zM3 12h4m10 0h4M12 3v4m0 10v4"),
        ("安全基线与容灾", "零公网裸奔、最小权限、3-2-1 备份与真实恢复演练标准", "docs/06-security.html", "M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6l7-3z"),
    ]
    platforms = [
        ("极空间 ZSpace", "docs/platforms/zspace.html"),
        ("Synology DSM", "docs/platforms/synology.html"),
        ("QNAP", "docs/platforms/qnap.html"),
        ("TrueNAS SCALE", "docs/platforms/truenas.html"),
        ("Unraid", "docs/platforms/unraid.html"),
        ("飞牛 fnOS", "docs/platforms/fnos.html"),
        ("UGREEN 绿联", "docs/platforms/ugreen.html"),
        ("自组 Linux NAS", "docs/platforms/linux-nas.html"),
    ]
    route_cards = "".join(
        f'<a class="route" href="{esc(link)}">'
        f'<span class="route-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{icon}"/></svg></span>'
        f'<strong>{esc(name)}</strong><span>{esc(desc)}</span><span class="arrow">阅读指南 →</span></a>'
        for name, desc, link, icon in routes
    )
    platform_pills = "".join(
        f'<a class="platform-pill" href="{esc(link)}">{esc(name)}</a>'
        for name, link in platforms
    )
    return (
        '<section class="routes" aria-label="核心学习路径">' + route_cards + '</section>'
        '<section class="platform-strip" aria-label="覆盖的主流 NAS 平台">'
        '<span class="strip-label">按平台直达</span>'
        '<div class="strip-pills">' + platform_pills + '</div>'
        '</section>'
    )

def render_planner(pages):
    path = 'docs/27-seven-day-playbook.md'
    sections = [h['id'] for h in pages[path]['headings'] if h['level'] == 2]
    steps = [
        ('盘点设备与目录','记录型号、系统和可用空间，划出独立测试目录。'),
        ('演练备份恢复','恢复一份测试文件，核对原件与副本的校验值。'),
        ('挂载与归档','用普通账号检查本机共享目录的访问范围。'),
        ('为代码留一份副本','记录提交版本和归档校验值，检查恢复记录。'),
        ('给 AI 只读权限','确认指定资料可读，范围外的文件无法访问。'),
        ('验证资料检索','从样本文档中找回原文件和页码。'),
        ('安排轻量自动化','检查审批、运行日志和失败通知。'),
    ]
    tabs, cards = [], []
    for n, (name, text) in enumerate(steps, 1):
        active = 'true' if n == 1 else 'false'
        url = page_path(path) + '#' + quote(sections[n-1])
        tabs.append(f'<button data-day="{n}" type="button" aria-pressed="{active}" aria-controls="day-{n}">{n:02d}</button>')
        cards.append(f'<div id="day-{n}" class="day" {"hidden" if n != 1 else ""}><b>{name}</b><p>{text}</p><a href="{url}">阅读本节 →</a></div>')
    return f'''<section class="intro">
  <div class="front"><div class="headline"><small>FREE NAS &nbsp; / &nbsp; PLAYBOOK</small>
    <h1>NAS 实战手册</h1><p>从第一块硬盘到第一次恢复，把每一步变成可以检查的结果。</p>
    <div class="short"><a href="docs/01-nas-fundamentals.html">选购与硬件 →</a><a href="docs/25-100-nas-plays.html">100 种玩法</a><a href="README.en.html">English guide</a></div></div>
    <svg class="rack" viewBox="0 0 215 196" aria-hidden="true"><defs>
<linearGradient id="nas-lid" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#cbe5ff"/><stop offset="1" stop-color="#568bf3"/></linearGradient>
<g id="bay"><path fill="url(#nas-lid)" d="M10 46L97 4l107 39-87 47Z"/><path fill="#2755ae" d="M10 46l107 44v28L10 74Z"/><path fill="#143465" d="M117 90l87-47v28l-87 47Z"/>
<path stroke="#c7ebff" d="M10 46l107 44 87-47" fill="none"/><path stroke="#132c57" stroke-width="5" d="M22 65l61 25"/><circle cx="102" cy="98" r="3" fill="#95f9ce"/>
<path stroke="#6792dc" stroke-width="2" d="M164 76l29-16m-29 21 29-16"/></g></defs>
<use href="#bay" y="76"/><use href="#bay" y="38"/><use href="#bay"/></svg>
  </div>
  <div id="practice" class="planner">
    <div class="plan-row"><strong>7 天实战路线</strong><a href="docs/27-seven-day-playbook.html">打开完整路线 ↗</a></div>
    <div class="days" role="group" aria-label="按天选择">{''.join(tabs)}</div>
    <div aria-live="polite">{''.join(cards)}</div>
    <div class="day-log">
      <button id="day-done" type="button" aria-pressed="false">标记完成</button>
      <span id="day-total" role="status">0 / 7</span>
      <button id="share-day" type="button" data-share>复制当天链接</button>
    </div>
    <small id="day-status" role="status"></small><details id="inquiry">
  <summary>咨询提纲 · 整理团队知识库需求</summary>
  <div class="brief-body">
    <p>如需 AI 工作流咨询，可先与 Andy 确认目标、交付和费用。使用本站无需咨询。</p>
    <label for="brief-draft">编辑咨询提纲</label>
    <textarea id="brief-draft" rows="6" maxlength="900" autocomplete="off" spellcheck="false" aria-describedby="brief-note"></textarea>
    <p id="brief-note">只在本页编辑。请勿填入密码、地址或内部资料。复制后可自行发给微信 AIPMAndy。</p>
    <div class="brief-actions">
      <button type="button" id="copy-brief">复制提纲</button>
      <a id="consult-scope" href="https://www.a6no1.cn/contact" target="_blank" rel="noopener noreferrer">查看咨询流程 ↗</a>
    </div>
    <div id="brief-status" role="status"></div>
  </div>
</details>
  </div>
</section>
<aside id="restore-check" aria-labelledby="restore-check-title">
  <h2 id="restore-check-title">备份任务显示成功，能确认文件可恢复吗？</h2>
  <p>还不能。第 2 天的验收依据是有独立副本，且测试文件与恢复到另一目录的副本具有相同的 SHA-256 校验值。</p>
  <p>这里只读验收标准。一个文件通过，也不能说明整个资料库都能恢复。</p>
  <div class="reading-links"><a href="?day=2#practice">定位第 2 天</a><a href="docs/27-seven-day-playbook.html#%E7%AC%AC%E4%BA%8C%E5%A4%A9%E5%85%88%E6%81%A2%E5%A4%8D%E5%86%8D%E5%A2%9E%E5%8A%A0%E5%BA%94%E7%94%A8">阅读验收标准</a><a href="docs/23-disaster-recovery-lab.html">第 23 章恢复实验</a><a href="llms.txt">AI 导读</a><a href="task.json">示例 JSON</a></div>
</aside>
'''


def layout(source, entry, pages, order):
    page = page_path(source)
    root = href_from(page, ".")
    prefix = "" if root == "." else root + "/"
    title = entry["title"]
    page_title = title if source == "README.md" else f"{title} | FreeNAS"
    canonical = SITE + ("" if page == "index.html" else quote(page, safe="/"))
    meta_desc = DEFAULT_DESC if source == "README.md" else entry["description"]
    # The navigation and footer are Chinese; identify the English article separately.
    article_language = "en" if source == "README.en.md" else "zh-CN"
    article_lang_attr = ' lang="en"' if article_language == "en" else ""
    body = MD.renderer.render(entry["tokens"], MD.options, {})
    en_title, en_summary = ENGLISH.get(source, (title, 'Read the full article below.'))
    if source == 'README.md':
        body = body.replace('<h1 ', '<h2 ', 1).replace('</h1>', '</h2>', 1)
    toc_html = render_toc(entry)
    has_toc = bool(toc_html)
    hero = render_hero(pages) if source == "README.md" else ""
    edit_url = f"{REPO}/blob/main/{quote(source, safe='/')}"

    schema = {
        "@context": "https://schema.org",
        "@type": "WebPage" if source == "README.md" else "TechArticle",
        "url": canonical, "name": page_title, "description": meta_desc,
        "inLanguage": article_language,
        "author": {"@type": "Person", "name": "AI酋长Andy", "url": WEBSITE},
        "isBasedOn": edit_url,
    }
    task_head = ""
    if source == "README.md":
        schema["hasPart"] = {'@type': 'WebPageElement', 'url': 'https://aipmandy.github.io/FreeNAS/#restore-check', 'name': '备份任务显示成功，能确认文件可恢复吗？', 'description': '还不能。第 2 天的验收依据是有独立副本，且测试文件与恢复到另一目录的副本具有相同的 SHA-256 校验值。', 'inLanguage': 'zh-CN'}
        task_head = '<link rel="describedby" type="application/json" href="task.json" title="只读示例 / Read-only example">'
    schema_json = json.dumps(schema, ensure_ascii=False).replace("<", "\\u003c")

    doc_meta = ""
    if source != "README.md":
        doc_meta = (
            '<div class="doc-meta">'
            f'<nav class="breadcrumbs" aria-label="面包屑导航"><a href="{esc(prefix)}index.html">首页</a>'
            f'<span aria-hidden="true">/</span><span>{esc(entry["category"])}</span></nav>'
            '<div class="doc-stats">'
            f'<span class="stat-pill">约 {entry["minutes"]} 分钟阅读</span>'
            f'<a class="edit-link" href="{esc(edit_url)}" target="_blank" rel="noopener">在 GitHub 查看源码 ↗</a>'
            '</div></div>'
        )

    article_cls = "doc-article is-home" if source == "README.md" else "doc-article"
    shell_cls = "shell has-toc" if has_toc else "shell"
    pager = render_pager(source, page, pages, order)

    brand_svg = (
        '<svg class="brand-mark" viewBox="0 0 64 64" width="28" height="28" aria-hidden="true">'
        '<rect width="64" height="64" rx="15" fill="currentColor" opacity="0.12"/>'
        '<rect x="13" y="15" width="38" height="9" rx="3" fill="currentColor"/>'
        '<rect x="13" y="28" width="38" height="9" rx="3" fill="currentColor" opacity="0.82"/>'
        '<rect x="13" y="41" width="38" height="9" rx="3" fill="currentColor" opacity="0.64"/>'
        '</svg>'
    )
    theme_init = (
        "<script>(function(){try{var t=localStorage.getItem('freenas-theme');"
        "if(!t){t=window.matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';}"
        "document.documentElement.dataset.theme=t;}catch(e){}})();</script>"
    )

    return f"""<!doctype html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{esc(meta_desc)}">
<meta name="theme-color" content="#f7f8fb">
<meta property="og:type" content="website">
<meta property="og:site_name" content="FreeNAS · AI酋长Andy">
<meta property="og:title" content="{esc(page_title)}">
<meta property="og:description" content="{esc(meta_desc)}">
<meta property="og:url" content="{esc(canonical)}">
<title>{esc(page_title)}</title>
<link rel="icon" type="image/svg+xml" href="{esc(prefix)}site/favicon.svg">
<link rel="canonical" href="{esc(canonical)}">
<link rel="alternate" type="text/plain" href="{esc(prefix)}llms.txt" title="FreeNAS 阅读指南">
<link rel="stylesheet" href="{esc(prefix)}site/style.css">
{theme_init}
{task_head}<script type="application/ld+json">{schema_json}</script>
<script defer src="{esc(prefix)}site/reader.js" blocking="render"></script>
<script defer src="{esc(prefix)}site/app.js" blocking="render"></script>
<meta property="og:image" content="https://aipmandy.github.io/FreeNAS/site/preview.png">
<meta property="og:image:alt" content="FreeNAS · NAS 实战手册">
<meta property="og:locale" content="zh_CN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://aipmandy.github.io/FreeNAS/site/preview.png">
</head>
<body data-root="{esc(prefix)}" data-en-title="{esc(en_title)}">
<div class="progress-bar" id="fn-progress" aria-hidden="true"></div>
<a class="skip" href="#fn-content">跳至正文</a>
<header class="top">
  <a class="wordmark" href="{esc(prefix)}index.html">{brand_svg}<span><b>FreeNAS</b><small>AI 时代 NAS 实战 · by AI酋长Andy</small></span></a>
  <nav aria-label="品牌与项目">
    <a href="{WEBSITE}">个人官网</a>
    <a href="{COMPANY_SITE}">公司官网</a>
    <a href="{REPO}">GitHub</a>
    <a href="https://x.com/AIPMAndy" target="_blank" rel="noopener noreferrer">X @AIPMAndy</a>
    <span class="wechat-contact"><code>微信 {CONTACT}</code><button type="button" class="wechat-btn" data-copy="{CONTACT}" aria-label="复制微信号 {CONTACT}">复制</button></span>
    <button id="language" type="button" lang="en" aria-label="EN · Switch to English">EN</button>
    <button type="button" class="theme-btn" id="fn-theme-toggle" aria-label="切换深浅色模式" title="切换深浅色模式"><svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20.5 14A9 9 0 0 1 10 3.5 8.8 8.8 0 1 0 20.5 14Z"/></svg></button>
  </nav>
</header>
{render_planner(pages) if source == "README.md" else ""}
<div class="{shell_cls}">
  <aside class="sidebar" aria-label="全站知识地图">
    <details id="fn-nav-details" open>
      <summary>知识地图（{len(pages)} 篇）</summary>
      <div class="navlinks">{nav(page, pages)}</div>
    </details>
  </aside>
  <main id="fn-content">
    <section class="searchbox" aria-label="站内搜索">
      <div class="search-head">
        <label for="fn-search">搜索全站文档</label>
        <span class="kbd-hint">快捷键 <kbd>/</kbd> 或 <kbd>⌘K</kbd></span>
      </div>
      <div class="search-input-wrap">
        <input type="search" id="fn-search" placeholder="试试备份、SMB、Docker" autocomplete="off">
        <button type="button" id="fn-search-clear" class="search-clear" hidden aria-label="清空搜索"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
      </div>
      <div id="fn-results" aria-live="polite"></div>
      <noscript>搜索需要 JavaScript，左侧知识地图及正文可离线直接阅读。</noscript>
    </section>
    {hero}
    {doc_meta}
    <div class="abstract en-only" lang="en"><strong>{esc(en_title)}</strong><p>{esc(en_summary)}</p>{'<span>Full text below in Chinese</span>' if source != 'README.en.md' else ''}</div>
    <article class="{article_cls}"{article_lang_attr}>{body}</article>
    {pager}
    <footer class="author">
      <div class="author-head">
        <strong>AI酋长Andy · 星觉科技</strong>
        <span class="author-badge">免费开源 · MIT</span>
      </div>
      <p>面向企业做 AI + IP 获客，面向个人做高管 AI 陪跑，并把一线实战开源成免费中文手册。文档全部免费阅读，无需加微信；交流 NAS、AI 工作流与合作，微信备注 <code>FreeNAS</code>。</p>
      <div class="actions">
        <a class="ghost" href="{WEBSITE}">个人官网 metaver.vip</a>
        <a class="ghost" href="{COMPANY_SITE}">公司官网 www.a6no1.cn</a>
        <a class="ghost" href="https://x.com/AIPMAndy" target="_blank" rel="noopener noreferrer">X @AIPMAndy</a>
        <a class="ghost" href="{SERVICES}">AI + IP / 陪跑服务</a>
        <span class="wechat-contact"><code>微信 {CONTACT}</code><button data-copy="{CONTACT}" type="button" aria-label="复制微信号 {CONTACT}">复制</button></span>
        <a class="ghost" href="{KB_SITE}">醒觉知识库</a>
        <a class="ghost" href="{REPO}">GitHub 仓库</a><button class="share-link" type="button" data-share>分享本页</button>
      </div>
      <small><a href="{esc(prefix)}llms.txt">手册导读</a> · <a href="{esc(edit_url)}">本文 Markdown 源文档及版本历史</a> · 来源日期以正文和 Git 历史为准，不将构建日期视为事实核验日期。</small>
      <small>独立开源知识库 · 非旧版 FreeNAS 系统 · 不隶属于任何 NAS 硬件或系统厂商</small>
      <p id="fn-copy-status" aria-live="polite"></p>
    </footer>
  </main>
  {toc_html}
</div>
<button type="button" id="fn-backtop" class="backtop" hidden aria-label="返回顶部" title="返回顶部">↑</button>
<div id="fn-toast" class="toast" role="status" aria-live="polite" hidden></div>
<script data-aw="pv-v1">
(() => {{
 if (location.origin!=='https://aipmandy.github.io' || top!==self || window.__awVisible || navigator.doNotTrack==='1' || navigator.globalPrivacyControl || navigator.webdriver) return;
 const path='/FreeNAS/';
 if (path==='/' ? !['/','/index.html'].includes(location.pathname) : !location.pathname.startsWith(path)) return;
 window.__awVisible=true;
 let sent=false;
 function show(){{
  if(sent || document.visibilityState!=='visible' || document.prerendering)return;
  requestAnimationFrame(()=>requestAnimationFrame(()=>{{
   if(sent || document.visibilityState!=='visible' || document.prerendering)return;
   sent=true;
   document.removeEventListener('visibilitychange',show);
   fetch('https://metaver.vip/api/analytics/collect',{{method:'POST',credentials:'omit',referrerPolicy:'no-referrer',keepalive:true,body:JSON.stringify({{type:'PAGE_VIEW',path,target:'pages:visible-v1'}})}}).catch(()=>{{}});
  }}));
 }}
 document.addEventListener('visibilitychange',show);
 show();
}})();
</script>
</body>
</html>"""

def build(out):
    out = out.resolve()
    if out != ROOT / "dist":
        raise ValueError("output must be repository dist/ (avoids accidental deletion)")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    paths = source_paths()
    pages = {p: parse(p) for p in paths}
    errors = []
    for p, entry in pages.items():
        resolve_links(p, entry, pages, errors)
    if errors:
        raise ValueError("Invalid internal links: " + repr(errors))
    order = ordered_reading_list(pages)
    index = []
    for p, entry in pages.items():
        page = page_path(p)
        dest = out / page
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(layout(p, entry, pages, order), encoding="utf-8")
        index.append({
            "url": page,
            "title": entry["title"],
            "enTitle": ENGLISH.get(p, [entry["title"], ""])[0],
            "enSummary": ENGLISH.get(p, ["", ""])[1],
            "category": entry["category"],
            "text": entry["plain"],
        })
    shutil.copytree(ROOT / "site", out / "site")
    shutil.copy2(ROOT / "task.json", out / "task.json")
    shutil.copy2(ROOT / "llms.txt", out / "llms.txt")
    (out / "search-index.json").write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")
    (out / ".nojekyll").touch()
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join("<url><loc>" + esc(SITE + ("" if e["url"] == "index.html" else quote(e["url"], safe="/"))) + "</loc></url>" for e in index)
        + "</urlset>",
        encoding="utf-8",
    )
    (out / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + SITE + "sitemap.xml\n", encoding="utf-8")
    print("Built", len(index), "pages; Markdown internal links checked.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    build(parser.parse_args().out)
