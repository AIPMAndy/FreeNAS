"""Chromium gate: generated docs and published site, no paid API."""
import argparse
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from playwright.sync_api import sync_playwright, expect

p = argparse.ArgumentParser()
p.add_argument("--url", required=True)
p.add_argument("--out", required=True, type=Path)
p.add_argument("--baseline", action="store_true")
args = p.parse_args()
args.out.mkdir(parents=True, exist_ok=True)

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for width in (360, 390, 1280):
        for theme in ("light", "dark"):
            ctx = browser.new_context(locale="zh-CN", viewport={"width": width, "height": 900},
                color_scheme=theme, reduced_motion="reduce", has_touch=width < 500,
                is_mobile=width < 500, permissions=["clipboard-read", "clipboard-write"])
            page = ctx.new_page()
            tag = f"{width}-{theme}"
            page.goto(args.url, wait_until="load")
            expect(page.locator("html")).to_have_attribute("data-theme", theme)
            page.screenshot(path=str(args.out / f"{tag}-home.png"), animations="disabled")
            page.locator("footer.author").scroll_into_view_if_needed()
            page.locator("footer.author").screenshot(path=str(args.out / f"{tag}-footer.png"), animations="disabled")
            if not args.baseline:
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), tag
                footer = page.locator("footer.author")
                if width < 500:
                    assert page.locator(".top").evaluate("(el) => getComputedStyle(el).position") == "static"
                    assert footer.evaluate("(el) => { const r = el.getBoundingClientRect(); const hit = document.elementFromPoint(r.left + 8, Math.max(1, r.top + 8)); return hit && el.contains(hit); }"), tag
                for href in ("https://x.com/AIPMAndy", "https://metaver.vip/", "https://www.a6no1.cn/", "https://metaver.vip/services"):
                    expect(footer.locator(f'a[href="{href}"]')).to_be_visible()
                for button in (page.locator(".top [data-copy]"), footer.locator("[data-copy]")):
                    expect(button).to_be_visible()
                    assert button.bounding_box()["height"] >= 44
                    if width < 500:
                        button.tap()
                    else:
                        button.click()
                    expect(page.locator("#fn-copy-status")).to_contain_text("已复制微信号 AIPMAndy")
                    assert page.evaluate("navigator.clipboard.readText()") == "AIPMAndy"
                # Explicit failure must be non-modal and never claim success.
                page.evaluate("Object.defineProperty(navigator.clipboard, 'writeText', {value: () => Promise.reject(new Error('denied')), configurable: true})")
                footer.locator("[data-copy]").click()
                expect(page.locator("#fn-copy-status")).to_contain_text("复制失败")
                expect(footer.locator(".wechat-contact code")).to_have_text("微信 AIPMAndy")
                assert footer.locator(".wechat-contact code").evaluate("(el) => getComputedStyle(el).userSelect") == "text"
                # Use keyboard to enter the contact control (no focus theft).
                footer.locator("[data-copy]").focus()
                page.keyboard.press("Shift+Tab")
                page.keyboard.press("Tab")
                expect(footer.locator("[data-copy]")).to_be_focused()
                page.keyboard.press("Enter")
                expect(footer.locator("[data-copy]")).to_be_focused()
                # Existing local full-text search + actual linked document.
                search = page.locator("#fn-search")
                search.fill("SMB")
                expect(page.locator(".search-hit").first).to_be_visible()
                links = page.locator(".search-hit")
                home_paths = {urlsplit(args.url).path, urlsplit(args.url).path + "index.html"}
                targets = links.evaluate_all("(els) => els.map(el => el.href)")
                target_index = next(i for i, url in enumerate(targets) if urlsplit(url).path not in home_paths)
                for _ in range(target_index + 1):
                    page.keyboard.press("ArrowDown")
                expect(links.nth(target_index)).to_have_class("search-hit is-active")
                with page.expect_navigation():
                    page.keyboard.press("Enter")
                expect(page).to_have_url(targets[target_index])
                assert urlsplit(page.url).path not in home_paths
                expect(page.locator("article")).to_be_visible()
                expect(page.locator("footer.author a[href='https://www.a6no1.cn/']")).to_be_visible()
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), tag
                assert page.evaluate("matchMedia('(prefers-reduced-motion: reduce)').matches")
                page.screenshot(path=str(args.out / f"{tag}-document.png"), animations="disabled")
                print("PASS", tag, "contact success/failure, keyboard, search navigation, viewport")
            # Exercise the English document itself, not a generic Chinese search hit.
            english_url = urljoin(args.url, "README.en.html")
            if args.baseline:
                page.goto(english_url, wait_until="load")
            else:
                details = page.locator("#fn-nav-details")
                if not details.evaluate("(el) => el.open"):
                    details.locator("summary").click()
                english_link = details.locator('a[href$="README.en.html"]')
                expect(english_link).to_have_count(1)
                english_link.click()
                expect(page).to_have_url(english_url)
                article = page.locator("article")
                expect(article).to_have_attribute("lang", "en")
                expect(article.get_by_role("heading", name="Build and Preview Locally")).to_be_visible()
                expect(article.locator("pre")).to_contain_text("python3 scripts/build_site.py")
                expect(article.get_by_role("link", name="Full Chinese Handbook")).to_have_attribute("href", "index.html")
                expect(article.locator('a[href="https://metaver.vip/services"]')).to_be_visible()
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), tag
                expect(page.locator("footer.author a[href='https://www.a6no1.cn/']")).to_be_visible()
                print("PASS", tag, "English article language, navigation, build commands, viewport")
            page.screenshot(path=str(args.out / f"{tag}-english-full.png"), full_page=True, animations="disabled")
            ctx.close()
    browser.close()
