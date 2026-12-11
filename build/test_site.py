import asyncio, subprocess, sys, os, zipfile, io, time
from playwright.async_api import async_playwright

ROOT = "/home/claude/jpgconverter/public"
T = "/home/claude/jpgbuild/testfiles"
PORT = 8765

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"], cwd=ROOT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
            ctx = await b.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900})
            page = await ctx.new_page()
            errs = []
            page.on("console", lambda m: errs.append(f"{m.type}: {m.text}") if m.type in ("error", "warning") else None)
            page.on("pageerror", lambda e: errs.append(f"pageerror: {e}"))
            await page.goto(f"http://127.0.0.1:{PORT}/heic-to-jpg.html")
            await page.set_input_files("#file", [f"{T}/IMG_4821.HEIC", f"{T}/dog.webp", f"{T}/logo.png", f"{T}/beach.avif", f"{T}/notimage.txt"])
            await page.wait_for_function("document.querySelector('#summary').textContent.includes('converted')", timeout=90000)
            print("summary:", await page.text_content("#summary"))
            for li in await page.query_selector_all("#list li"):
                print("  ", (await li.inner_text()).replace("\n", " | "))
            print("notice:", await page.is_hidden("#notice"), await page.text_content("#notice"))
            print("upsell visible:", await page.is_visible("#upsell"))
            async with page.expect_download() as d:
                await page.click("#dlall")
            dl = await d.value
            data = open(await dl.path(), "rb").read()
            z = zipfile.ZipFile(io.BytesIO(data))
            print("zip:", dl.suggested_filename, [(i.filename, i.file_size) for i in z.infolist()], "testzip:", z.testzip())
            from PIL import Image
            for i in z.infolist():
                im = Image.open(io.BytesIO(z.read(i.filename))); print("   ", i.filename, im.format, im.size, im.mode)
            await page.screenshot(path="/home/claude/jpgbuild/shot-heic.png", full_page=False)
            # PDF mode
            await page.click(".seg button[data-type='application/pdf']")
            await page.wait_for_function("!document.querySelector('#dlall').disabled && document.querySelector('#summary').textContent.includes('converted')", timeout=90000)
            async with page.expect_download() as d:
                await page.click("#dlall")
            dl = await d.value
            pdf = open(await dl.path(), "rb").read()
            open("/home/claude/jpgbuild/test.pdf", "wb").write(pdf)
            print("pdf:", dl.suggested_filename, len(pdf))
            # PNG mode, single file
            await page.click("#clear")
            await page.click(".seg button[data-type='image/png']")
            await page.set_input_files("#file", [f"{T}/IMG_4821.HEIC"])
            await page.wait_for_function("document.querySelector('#summary').textContent.includes('converted')", timeout=60000)
            print("png summary:", await page.text_content("#summary"), await page.text_content("#dlall"))
            # sample button
            await page.click("#clear")
            await page.click(".seg button[data-type='image/jpeg']")
            await page.click("#sample")
            await page.wait_for_function("document.querySelector('#summary').textContent.includes('converted')", timeout=60000)
            print("sample:", await page.text_content("#summary"), await page.eval_on_selector("#list", "e => e.innerText"))
            print("errors:", errs)
            # screenshots of key pages
            for name in ["index", "heic-to-jpg", "how-to-convert-heic-to-jpg", "best-heic-to-jpg-converter", "windows-app"]:
                await page.goto(f"http://127.0.0.1:{PORT}/{name}.html")
                await page.screenshot(path=f"/home/claude/jpgbuild/shot-{name}.png", full_page=True)
            m = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1)
            mp = await m.new_page()
            await mp.goto(f"http://127.0.0.1:{PORT}/heic-to-jpg.html")
            await mp.screenshot(path="/home/claude/jpgbuild/shot-mobile.png", full_page=False)
            await b.close()
    finally:
        srv.terminate()

asyncio.run(main())
