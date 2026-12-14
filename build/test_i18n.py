"""Opens every translated page in Chrome, converts real files with the in-page converter and checks the text."""
import asyncio, subprocess, sys, os, time, re, json
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(__file__))
import gen_i18n
ROOT = "/home/claude/jpgconverter/public"; T = "/home/claude/jpgbuild/testfiles"; PORT = 8766
OUT = "/home/claude/jpgbuild/i18n-shots"; os.makedirs(OUT, exist_ok=True)
EN_WORDS = re.compile(r"\b(Download|Converting|converted|failed|Choose files|Start over|Drop images|Frequently asked|Windows app|Get it from)\b")

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    bad = 0
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
            for d in gen_i18n.LANGS:
                ctx = await b.new_context(viewport={"width": 1280, "height": 900}, locale=d["hreflang"],
                                          user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36")
                page = await ctx.new_page(); errs = []
                page.on("pageerror", lambda e: errs.append(str(e)))
                page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                await page.goto(f"http://127.0.0.1:{PORT}/{d['path']}/index.html")
                await page.set_input_files("#file", [f"{T}/IMG_4821.HEIC", f"{T}/dog.webp", f"{T}/logo.png"])
                await page.wait_for_function("!document.querySelector('#dlall').disabled", timeout=90000)
                summ = await page.text_content("#summary"); items = await page.eval_on_selector("#list", "e => e.innerText")
                done = await page.text_content("[data-done]"); dl = await page.text_content("#dlall")
                await page.set_input_files("#file", [f"{T}/notimage.txt"])
                notice = await page.text_content("#notice")
                vis = await page.evaluate("document.body.innerText")
                leftovers = sorted(set(EN_WORDS.findall(vis)))
                await page.screenshot(path=f"{OUT}/{d['path']}-home.png")
                for kind, slug in (("guide", "open-heic-files-on-windows"), ("app", "windows-app")):
                    await page.goto(f"http://127.0.0.1:{PORT}/{d['path']}/{slug}.html")
                    await page.screenshot(path=f"{OUT}/{d['path']}-{kind}.png", full_page=True)
                    v = await page.evaluate("document.body.innerText")
                    leftovers += [w for w in EN_WORDS.findall(v) if w not in leftovers]
                ok = summ and "3" in summ and not errs and not leftovers and notice
                bad += 0 if ok else 1
                print(f"{'OK ' if ok else 'BAD'} {d['path']:8} summary={summ!r} done={done!r} dl={dl!r}\n     items={items.replace(chr(10),' | ')[:160]!r}\n     notice={notice[:90]!r} leftovers={leftovers} errors={errs[:3]}")
                await ctx.close()
            # Language bar: an English page opened by a Japanese browser offers the Japanese page
            ctx = await b.new_context(locale="ja-JP"); page = await ctx.new_page()
            await page.goto(f"http://127.0.0.1:{PORT}/heic-to-jpg.html")
            bar = await page.query_selector(".langbar")
            print("langbar on /heic-to-jpg for ja-JP:", bar and await bar.inner_text(), bar and await page.eval_on_selector(".langbar a", "a => a.getAttribute('href')"))
            await page.goto(f"http://127.0.0.1:{PORT}/privacy.html")
            print("langbar on /privacy (no translation):", await page.query_selector(".langbar"))
            await ctx.close()
            # Phone visitor on a German page gets the German 'email me the link' button
            ctx = await b.new_context(locale="de-DE", user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148", viewport={"width": 390, "height": 844})
            page = await ctx.new_page(); await page.goto(f"http://127.0.0.1:{PORT}/de/windows-app.html")
            print("phone de:", await page.eval_on_selector("[data-app]", "e => e.innerText"), "|", await page.eval_on_selector(".cta-note", "e => e.innerText"))
            print("mailto:", (await page.eval_on_selector("[data-mail]", "a => a.href"))[:160])
            await page.screenshot(path=f"{OUT}/de-phone-app.png")
            await ctx.close(); await b.close()
    finally:
        srv.terminate()
    print("BAD PAGES:", bad)
asyncio.run(main())
