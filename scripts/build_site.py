#!/usr/bin/env python3
"""Build static, searchable HTML from public Markdown. No runtime CDN."""
import argparse
import html
import json
import posixpath
import re
import shutil
from pathlib import Path
from urllib.parse import unquote, urlsplit, quote
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/AIPMAndy/FreeNAS"
SITE = "https://aipmandy.github.io/FreeNAS/"
WEBSITE = "https://metaver.vip/"
CONTACT = "AIPMAndy"
MD = MarkdownIt("commonmark", {"html": False}).enable("table")
BRAND = re.compile(r"<!-- andy-contact:start -->.*?<!-- andy-contact:end -->", re.S)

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

def parse(source):
    raw = BRAND.sub("", (ROOT / source).read_text(encoding="utf-8"))
    tokens = MD.parse(raw)
    ids = set()
    title = source
    for i, tok in enumerate(tokens):
        if tok.type == "heading_open":
            name = tokens[i+1].content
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
    return {"raw": raw, "tokens": tokens, "title": title, "ids": ids}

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
        elif (ROOT / rel / "README.md").is_file() and rel+"/README.md" in pages:
            dest = href_from(page, page_path(rel+"/README.md"))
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

def nav(page, pages):
    groups = [("快速开始", ["README.md", "docs/27-seven-day-playbook.md", "docs/25-100-nas-plays.md", "docs/26-zspace-agent-skill.md"]),
              ("全部章节", sorted(p for p in pages if p.startswith("docs/") and "/platforms/" not in p)),
              ("品牌专项", sorted(p for p in pages if "/platforms/" in p)),
              ("模板与项目", sorted(p for p in pages if p.startswith("examples/") or p in ("README.en.md", "CONTRIBUTING.md", "SECURITY.md")))]
    output = []
    for title, paths in groups:
        output.append("<h2>"+esc(title)+"</h2><ul>")
        for path in paths:
            if path in pages:
                url = href_from(page, page_path(path))
                current = ' aria-current="page"' if page == page_path(path) else ""
                output.append('<li><a href="'+esc(url)+'"'+current+'>'+esc(pages[path]["title"])+'</a></li>')
        output.append("</ul>")
    return "".join(output)

def layout(source, entry, pages):
    page = page_path(source)
    root = href_from(page, ".")
    prefix = "" if root == "." else root+"/"
    title = entry["title"]
    canonical = SITE + ("" if page == "index.html" else quote(page, safe="/"))
    body = MD.renderer.render(entry["tokens"], MD.options, {})
    hero = ""
    if source == "README.md":
        items = [
            ("7 天实战", "从备份、挂载到 AI 只读接入", "docs/27-seven-day-playbook.html"),
            ("100 种玩法", "家庭、开发者、AI Agent 与运维", "docs/25-100-nas-plays.html"),
            ("极空间 Skill", "官方安装、OAuth 与权限验收", "docs/26-zspace-agent-skill.html"),
            ("代码归档", "GitHub、Mac、NAS 的可靠分工", "docs/09-github-mac-nas-workflow.html")]
        hero = '<section class="hero"><span class="eyebrow">OPEN KNOWLEDGE · PRIVATE DATA</span><h1>NAS，不只是硬盘。</h1><p>把文件、代码、知识库和 AI Agent 连接起来，构建自己的私人数据中心。</p><div class="actions"><a class="primary" href="docs/27-seven-day-playbook.html">从 7 天路线开始</a><a href="'+REPO+'">GitHub 源码</a></div><div class="metrics"><span><b>100</b> 种玩法</span><span><b>8</b> 个平台</span><span><b>AI</b> Agent 实战</span></div></section><section class="routes" aria-label="快速入口">'
        for name, desc, link in items:
            hero += '<a class="route" href="'+esc(link)+'"><strong>'+esc(name)+'</strong><span>'+esc(desc)+'</span><span class="arrow">阅读指南 →</span></a>'
        hero += "</section>"
    return """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="FreeNAS：AI 时代的 NAS 私有数据中心开源实战手册，AI 酋长 Andy 维护。">
<meta name="theme-color" content="#f6f7fa"><title>"""+esc(title)+""" | FreeNAS</title>
<link rel="canonical" href=\""""+esc(canonical)+"""\"><link rel="stylesheet" href=\""""+esc(prefix)+"""site/style.css">
<script defer src=\""""+esc(prefix)+"""site/app.js"></script></head>
<body data-root=\""""+esc(prefix)+"""\"><a class="skip" href="#content">跳至正文</a>
<header class="top"><a class="wordmark" href=\""""+esc(prefix)+"""index.html">FreeNAS <small>by AI 酋长 Andy</small></a>
<nav aria-label="品牌与项目"><a href="https://metaver.vip/">个人官网</a><a href=\""""+REPO+"""\">GitHub</a><button type="button" data-copy="AIPMAndy">微信 AIPMAndy · 复制</button></nav></header>
<div class="shell"><aside><details open><summary>知识地图</summary><div class="navlinks">"""+nav(page,pages)+"""</div></details></aside>
<main id="content"><section class="searchbox"><label for="search">搜索全站文档</label><input type="search" id="search" placeholder="例如：SMB、极空间、AI Agent、备份"><div id="results" aria-live="polite"></div><noscript>搜索需要 JavaScript，左侧知识地图及正文不需要。</noscript></section>
"""+hero+"""<article>"""+body+"""</article>
<footer class="author"><strong>AI 酋长 Andy</strong><p>AI 产品化、开源实战与 AI 醒觉社。文档免费阅读；交流 NAS、AI 工作流与企业落地，微信备注 FreeNAS。</p><div class="actions"><a class="primary" href="https://metaver.vip/">访问个人官网</a><button data-copy="AIPMAndy" type="button">复制微信 AIPMAndy</button><a href="https://kb.metaver.vip/">醒觉知识库</a></div><small>独立开源知识库 · MIT · 非厂商官方项目</small><p id="copy-status" aria-live="polite"></p></footer>
</main></div></body></html>"""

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
        raise ValueError("Invalid internal links: "+repr(errors))
    index = []
    for p, entry in pages.items():
        page = page_path(p)
        dest = out / page
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(layout(p, entry, pages), encoding="utf-8")
        index.append({"url": page, "title": entry["title"], "text": entry["raw"]})
    shutil.copytree(ROOT / "site", out / "site")
    shutil.copy2(ROOT / "llms.txt", out / "llms.txt")
    (out / "search-index.json").write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")
    (out / ".nojekyll").touch()
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join("<url><loc>"+esc(SITE+quote(e["url"],safe="/"))+"</loc></url>" for e in index)+"</urlset>", encoding="utf-8")
    print("Built",len(index),"pages; Markdown internal links checked.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    build(parser.parse_args().out)
