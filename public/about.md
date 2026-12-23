# About jpgconverter.app

> jpgconverter.app is a free, private image converter by Alchemforge Inc. Images are converted in your browser and never uploaded.

Canonical page: https://jpgconverter.app/about

A free image converter built on one idea: your photos shouldn't have to leave your device to change format.

jpgconverter.app is made by **Alchemforge Inc.**, a small software company in New York that also makes [Offline Photo Converter](https://jpgconverter.app/windows-app) for Windows and other tools at [software.alchemforge.com](https://software.alchemforge.com/).

Alchemforge was founded by **Mendy Schonfeld**, who builds and maintains this site and the app himself. He started both after running into the same problem many people have: iPhone photos that won't open on a Windows PC, and online converters that want you to upload your private photos first.

## How it works

When you open a converter page, your browser downloads the page and a small conversion engine once. After that, every image you add is decoded and re-encoded **on your device**:

- **HEIC and HEIF** photos are decoded with [libheif](https://github.com/strukturag/libheif), compiled to WebAssembly and loaded through the open-source [heic-to](https://github.com/hoppergee/heic-to) library (LGPL-3.0).
- **PNG, WebP, AVIF, GIF, BMP and JPG** are decoded by your browser's own image support.
- The result is saved with your browser's built-in encoders, and PDFs and ZIP files are assembled in the page itself.

No image data is sent to us or anyone else. That's why there are no daily limits: there are no servers doing the work.

## Contact

Questions, bugs or ideas: [mendy@alchemforge.com](mailto:mendy@alchemforge.com).

---
jpgconverter.app by Alchemforge Inc. Updated 2026-12-11.
