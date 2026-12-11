# jpgconverter.app

Free image converter that runs in the browser (HEIC, PNG, WebP, AVIF → JPG/PNG/WebP/PDF). Nothing is uploaded.

- `public/` is the website, deployed by Cloudflare Pages (build output directory: `public`, no build command).
- `build/` holds the page generator. Edit the `pages_*.py` content files, then run `python3 build/gen.py` to regenerate HTML, Markdown twins, sitemap and llms.txt.

By Alchemforge Inc.
