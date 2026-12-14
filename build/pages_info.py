INFO = [
dict(
    slug="windows-app", nav="Windows app", kind="info",
    title="Offline Photo Converter: HEIC to JPG App for Windows 11 & 10",
    desc="Convert HEIC, AVIF, WebP and PNG to JPG on Windows: whole folders, right-click Convert to JPG, keeps date taken, works offline. Free for your first 20 photos; unlimited $9.99 once.",
    h1="Offline Photo Converter for Windows",
    lede="Turn iPhone HEIC photos, and AVIF, WebP or PNG, into JPGs right inside Windows. One photo or a whole folder, without uploading anything.",
    body="""
## Why a desktop app?

The [browser converter](/heic-to-jpg) on this site is perfect for a handful of photos. If you get iPhone photos on your PC every week, or you're sorting out years of backups, a desktop app is faster and keeps more:

- **Right-click → Convert to JPG.** Select photos in File Explorer and convert them without opening anything. On Windows 11 it's under *Show more options*.
- **Whole folders.** Add a top folder and every supported photo in every subfolder is converted, in the same order File Explorer shows them.
- **Keeps the details that matter.** The date taken, camera model and other photo info are copied into the JPG, and the new file gets the original's dates, so galleries sort correctly.
- **Privacy options.** Tick *Remove location* to strip GPS coordinates before sharing, while keeping the date.
- **Resize for email and the web**: 2560, 1920 or 1280 pixels.
- **Choose where copies go**: next to the originals, in a *Converted* subfolder, or any folder. Originals are never changed or deleted.
- **Works offline**, with its own HEIC and AVIF decoders, so you don't need Microsoft's $0.99 HEVC extension.

## Formats

| In | Out |
|---|---|
| HEIC, HEIF, AVIF, WebP, PNG, JPG, TIFF, BMP, GIF, JPEG XL | JPG, PNG, WebP |

## Price

| | Free | Unlimited |
|---|---|---|
| Photos | First 20 | Unlimited |
| All features | Yes | Yes |
| Price | $0 | **$9.99 one-time**, no subscription |
| Licence | | Works on up to 3 PCs |

[Get it from the Microsoft Store](https://apps.microsoft.com/detail/9MSS1XK1V06N?mode=direct) · [Direct download (.exe)]({EXE})

**How to unlock unlimited:** in the app, click **Unlock unlimited**. In the Microsoft Store version you pay through your Microsoft account. In the direct-download version you buy a licence key on [Gumroad]({BUY}) and paste it in; the key works on up to 3 PCs. A Gumroad key can't unlock the Store version, so buy inside the version you installed.

## Installing

The easiest way is the [Microsoft Store](https://apps.microsoft.com/detail/9MSS1XK1V06N?mode=direct): it installs and updates the app automatically, with no security warnings. You can also download the installer directly. Because the app is new, Windows SmartScreen may show *Windows protected your PC* for the direct download; click **More info → Run anyway**. The app is made by Alchemforge Inc.

**Requirements:** 64-bit Windows 10 (version 1809 or later) or Windows 11.

## In your language

The app speaks 13 languages and picks the one Windows uses, with nothing to set up: English, 日本語 (Japanese), Español (Spanish), Deutsch (German), Français (French), 简体中文 (Simplified Chinese), 繁體中文 (Traditional Chinese), Português (Brazilian Portuguese), Italiano (Italian), 한국어 (Korean), Nederlands (Dutch), Polski (Polish) and Türkçe (Turkish). The Microsoft Store listing and this website are translated too: see the language list at the bottom of the page.
""",
    faq=[
        ("Is Offline Photo Converter free?", "Yes, for your first 20 photos, with every feature. Unlimited conversions are a one-time $9.99, with no subscription."),
        ("Are my photos uploaded anywhere?", "No. Everything happens on your PC, and the app works with no internet connection. The only online step is activating a licence key once if you buy unlimited."),
        ("Does it keep the date taken and rotate photos correctly?", "Yes. The date taken, camera model and other photo details are kept, photos are turned upright, and the new file gets the original's dates."),
        ("Do I need Microsoft's HEVC Video Extension?", "No. The app has its own HEIC and AVIF decoders, so it converts photos even on a PC where Windows itself can't open them."),
        ("Can I convert a whole iPhone backup folder?", "Yes. Add the top folder and every supported photo in its subfolders is converted. Adding the same folder again later skips the copies made last time."),
        ("What happens to Live Photos?", "The still photo is converted. The short video part of a Live Photo is a separate .MOV file and is left as it is."),
        ("Will it change my original files?", "Never. It always writes new copies; if a copy already exists, it keeps both by adding a number."),
        ("How is it different from the website?", "The website converts up to 30 images at a time on any device and strips all photo details. The app handles whole folders, integrates with File Explorer and keeps the date taken."),
    ],
),
dict(
    slug="guides", nav="Guides", kind="hub",
    title="HEIC & Image Conversion Guides | jpgconverter.app",
    desc="Plain-English guides to HEIC, JPG and other image formats: how to convert HEIC to JPG, open HEIC on Windows, batch convert, and make your iPhone save JPG.",
    h1="Guides",
    lede="Short, practical guides to iPhone photos, HEIC and image formats on Windows, Mac and phones.",
    body="Looking for a quick fix instead? Use the free [HEIC to JPG converter](/heic-to-jpg). It runs in your browser and uploads nothing.",
),
dict(
    slug="compare", nav="Compare", kind="hub",
    title="HEIC and Image Converter Comparisons | jpgconverter.app",
    desc="Honest comparisons of HEIC to JPG converters and online image converters: CloudConvert, FreeConvert, iLoveIMG, iMazing Converter, CopyTrans HEIC and our own tools.",
    h1="Compare image converters",
    lede="Fair, side-by-side comparisons of popular converters, including where they beat ours.",
    body="All details about other products were checked on their own websites in December 2026 and may change. Disclosure: jpgconverter.app and Offline Photo Converter are made by us, Alchemforge Inc.",
),
dict(
    slug="about", nav="About", kind="info",
    title="About jpgconverter.app",
    desc="jpgconverter.app is a free, private image converter by Alchemforge Inc. Images are converted in your browser and never uploaded.",
    h1="About jpgconverter.app",
    lede="A free image converter built on one idea: your photos shouldn't have to leave your device to change format.",
    body="""
jpgconverter.app is made by **Alchemforge Inc.**, a small software company in New York that also makes [Offline Photo Converter](/windows-app) for Windows and other tools at [software.alchemforge.com](https://software.alchemforge.com/).

## How it works

When you open a converter page, your browser downloads the page and a small conversion engine once. After that, every image you add is decoded and re-encoded **on your device**:

- **HEIC and HEIF** photos are decoded with [libheif](https://github.com/strukturag/libheif), compiled to WebAssembly and loaded through the open-source [heic-to](https://github.com/hoppergee/heic-to) library (LGPL-3.0).
- **PNG, WebP, AVIF, GIF, BMP and JPG** are decoded by your browser's own image support.
- The result is saved with your browser's built-in encoders, and PDFs and ZIP files are assembled in the page itself.

No image data is sent to us or anyone else. That's why there are no daily limits: there are no servers doing the work.

## Contact

Questions, bugs or ideas: [mendy@alchemforge.com](mailto:mendy@alchemforge.com).
""",
),
dict(
    slug="privacy", nav="Privacy", kind="info",
    title="Privacy Policy | jpgconverter.app",
    desc="jpgconverter.app converts images in your browser. Your files are never uploaded. No cookies, no ads, no third-party trackers; only anonymous page counts.",
    h1="Privacy policy",
    lede="Short version: your images never leave your device, and we don't track you. We only count anonymous page views.",
    body="""
*Last updated: December 13, 2026*

## Your files

Images you add to a converter on jpgconverter.app are processed **entirely in your web browser**. They are not uploaded to our servers or to any third party, and we cannot see them. Converted files exist only in your browser's memory until you save them, and are discarded when you close or reload the page.

## What the site collects

- **No cookies, no ads, no third-party trackers, no accounts.**
- **Anonymous counts.** To learn which pages help people, the site counts page views and clicks on its own buttons (such as Download), and how many images were converted, but never which images. For each count it keeps only the page, the country, the type of device (for example Windows or iPhone) and the website you came from. It does not store your IP address or anything else that identifies you.
- The site is hosted on **Cloudflare**. Like any web host, Cloudflare processes standard request data (such as IP address, browser type and the page requested) to deliver the site and protect it from abuse. See [Cloudflare's privacy policy](https://www.cloudflare.com/privacypolicy/).

## Links to other sites

Pages link to our Windows app's download and to Gumroad for purchases. Those sites have their own privacy policies.

## Contact

Alchemforge Inc. · [mendy@alchemforge.com](mailto:mendy@alchemforge.com)
""",
),
]
