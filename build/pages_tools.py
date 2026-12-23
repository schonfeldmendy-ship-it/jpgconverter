# Converter pages for jpgconverter.app. Markdown bodies; {APP} {EXE} {BUY} are filled in by gen.py.

TOOLS = [
dict(
    slug="", nav="All converters", kind="tool", out="image/jpeg", src="Images",
    title="JPG Converter: Convert HEIC, PNG, WebP, AVIF to JPG Free",
    desc="Free JPG converter that runs in your browser. Convert HEIC, PNG, WebP, AVIF, GIF and BMP images to JPG, PNG or PDF. No upload, no sign-up, no watermark.",
    h1="Convert any image to JPG, free and private",
    sub="Drop HEIC, PNG, WebP, AVIF, GIF or BMP images and get JPGs in seconds. The conversion happens on your own device, so nothing is uploaded.",
    drop="Drop images here",
    body="""
## A JPG converter that never sees your photos

Most online converters upload your files to a server, convert them there, and send them back. This one doesn't. When you drop an image on the box above, your own browser decodes it and saves it as a new JPG, PNG, WebP or PDF. The page doesn't upload anything, so there's nothing to wait for and nothing stored anywhere.

That also means there's no daily limit, no account and no watermark. The only limit is 30 images per batch, so your browser doesn't run out of memory. When a batch is done, add the next one.

## Which formats can I convert?

| From | To | Good for |
|---|---|---|
| **HEIC / HEIF** (iPhone photos) | JPG, PNG, WebP, PDF | Opening iPhone photos on Windows, Android, websites and forms |
| **PNG** | JPG, WebP, PDF | Making screenshots and graphics smaller |
| **WebP** | JPG, PNG | Images saved from websites that other apps won't open |
| **AVIF** | JPG, PNG | Newer web images that older software can't read |
| **JPG** | PNG, WebP, PDF | Transparency workflows, smaller web images, documents |
| **GIF, BMP** | JPG, PNG | Old formats; the first frame of a GIF is used |

Pick the output format with the **JPG / PNG / WebP / PDF** switch above the list. JPG is the safest choice: it opens on every phone, computer, website and printer.

## Popular converters

Each page below has the same converter, set up for that format, plus tips for that conversion:

- [HEIC to JPG](/heic-to-jpg): iPhone photos to JPG
- [PNG to JPG](/png-to-jpg): smaller files from screenshots and graphics
- [WebP to JPG](/webp-to-jpg): images saved from websites
- [JPG to PNG](/jpg-to-png)
- [AVIF to JPG](/avif-to-jpg)
- [HEIC to PNG](/heic-to-png)
- [HEIC to PDF](/heic-to-pdf): put iPhone photos in one PDF
- [JPG to PDF](/jpg-to-pdf)

## Quality: will my images look worse?

At the default **High** setting (92% JPEG quality), the difference from the original is very hard to see, even when you zoom in. Choose **Smaller file** (80%) for email and websites, or **Maximum** if you'll edit the image later. The **Size** option can shrink the longest side to 2560, 1920 or 1280 pixels, which is often enough for sharing and makes files much smaller.

Converting a PNG with a transparent background to JPG fills the transparent areas with white, because JPG can't store transparency. Choose PNG or WebP output if you need to keep it.

## What happens to photo details like date and location?

The converted file contains only the picture. Hidden details stored in the original are left out, including the GPS location, the date taken and the camera model. That's handy before posting a photo online. If you need to **keep** the date taken, for example so your gallery stays in order, use the free Windows app below. It copies those details into the new JPG and can remove just the location.
""",
    faq=[
        ("Is this JPG converter really free?", "Yes. There's no fee, no account, no watermark and no daily limit. You can convert up to 30 images per batch and as many batches as you like."),
        ("Are my images uploaded to a server?", "No. The page loads once, and after that your browser does all of the work. You can even disconnect from the internet after the page has loaded and it keeps working."),
        ("Which image formats can I convert to JPG?", "HEIC and HEIF (iPhone photos), PNG, WebP, AVIF, GIF, BMP and JPG itself. You can also save as PNG, WebP or a PDF."),
        ("Does it work on iPhone, Android and Mac?", "Yes. It works in current versions of Chrome, Edge, Safari and Firefox on Windows, Mac, Linux, Android and iPhone."),
        ("Why is my JPG bigger than the HEIC or WebP file?", "HEIC, WebP and AVIF compress better than JPG, so the same photo usually takes more space as a JPG. Choose Smaller file or a smaller Size if the file needs to be small."),
        ("Can I convert a whole folder of photos?", "In this browser tool, up to 30 at a time. Dragging a folder works. For hundreds or thousands of photos, the free Offline Photo Converter app for Windows converts whole folders, including subfolders, in one go."),
        ("Is there a limit on file size?", "There's no set limit. Very large images (over about 50 megapixels) may be slow on phones with little memory."),
    ],
),
dict(
    slug="heic-to-jpg", nav="HEIC to JPG", kind="tool", out="image/jpeg", src="HEIC",
    title="HEIC to JPG Converter: Free, Private, No Upload",
    desc="Convert iPhone HEIC photos to JPG in your browser. Free, unlimited, no sign-up and nothing is uploaded. Batch convert up to 30 photos at once and download a ZIP.",
    h1="HEIC to JPG converter",
    sub="Turn iPhone HEIC photos into JPGs that open everywhere. Free, no sign-up, and your photos never leave your device.",
    drop="Drop HEIC photos here",
    sample=True,
    body="""
## How to convert HEIC to JPG

1. **Add your photos.** Drop .HEIC files (or a folder) on the box above, or click **Choose files**. On an iPhone, tap the box and pick photos from your library.
2. **Keep JPG selected** and choose a quality. **High** is right for almost everyone.
3. **Download.** Save each JPG, or click **Download all (ZIP)** to get the whole batch in one file.

The first HEIC photo takes a moment longer, because your browser loads the HEIC decoder (about 3 MB, only once). After that, each photo takes a second or two.

## Why iPhone photos are HEIC

Since iOS 11 in 2017, iPhones save photos as **HEIC** (High Efficiency Image Container) by default. HEIC uses HEVC compression, the same technology as modern 4K video, so a photo takes roughly half the space of a JPG with the same quality. That's great for your iPhone's storage.

The catch is compatibility. Windows needs extra Microsoft Store extensions to open HEIC. Many websites, online forms, older photo editors and printing kiosks don't accept HEIC at all. JPG has worked everywhere for more than 30 years, so converting is the simplest fix. See [What is a HEIC file?](/what-is-heic) for the details.

## HEIC to JPG, three ways compared

| Method | Best for | Uploads photos? | Keeps date taken? |
|---|---|---|---|
| **This page** | A few to 30 photos at a time, on any device | No | No (removed for privacy) |
| **[Offline Photo Converter](#windows-app)** (Windows app) | Whole folders, hundreds of photos, right-click in File Explorer | No | Yes |
| Typical online converters | One-off files | Yes, to their servers | Varies |

Want to stop the problem at the source? Your iPhone can save new photos as JPG, or convert them automatically when you copy them to a computer. Our guide [How to make your iPhone save photos as JPG](/iphone-save-photos-as-jpg) shows both settings.

## Tips for the best results

- **Live Photos:** the still photo is converted. The short video part is a separate .MOV file and isn't affected.
- **Rotation:** photos are turned the right way up automatically, so portrait shots stay portrait.
- **Colours:** iPhone photos use the wide "Display P3" colour range. Your browser converts them to standard sRGB colours, which is what JPG viewers expect.
- **File size:** a 12-megapixel iPhone photo usually becomes a 2–4 MB JPG at High quality. Pick **1920 px** to get files under 1 MB for email.
""",
    faq=[
        ("How do I convert HEIC to JPG for free?", "Drop your HEIC photos on this page, keep JPG selected and click Download all. It's free with no daily limit, and the photos are converted in your browser rather than uploaded."),
        ("Is it safe to convert HEIC photos online here?", "Yes. Unlike most online converters, this page never uploads your photos. The HEIC decoder runs inside your browser, so your photos stay on your device."),
        ("Does converting HEIC to JPG lose quality?", "Very little. At the default High setting (92% quality), the JPG looks the same as the original to the eye. The JPG file is usually larger than the HEIC because JPG compresses less efficiently."),
        ("Can I convert HEIC to JPG on Windows 10 or 11 without the HEVC extension?", "Yes. This page has its own HEIC decoder, so it works even if Windows can't open the photos. The Offline Photo Converter app for Windows also includes its own decoder."),
        ("How many HEIC files can I convert at once?", "Up to 30 per batch, with no daily limit. For larger batches, convert in several rounds or use the Windows app, which handles whole folders."),
        ("Why does my converted JPG not show the date taken?", "This browser tool saves only the picture and leaves out hidden details such as the date, camera and GPS location. If you need the date taken kept, use Offline Photo Converter for Windows, which copies it to the JPG."),
        ("Can I convert HEIC to JPG on iPhone?", "Yes. Open this page in Safari, tap the box, choose photos and download the JPGs. They're saved to Downloads in the Files app. You can also change Settings → Camera → Formats → Most Compatible so new photos are JPG."),
        ("What is the difference between HEIC and HEIF?", "HEIF is the file format standard; HEIC is HEIF with HEVC-compressed images, which is what iPhones produce. Both .heic and .heif files work here, and there is a [HEIF to JPG converter](/heif-to-jpg) page with tips for camera .hif files."),
    ],
),
dict(
    slug="heif-to-jpg", nav="HEIF to JPG", kind="tool", out="image/jpeg", src="HEIF",
    title="HEIF to JPG Converter: Free, No Upload (.heif, .heic, .hif)",
    desc="Convert HEIF images to JPG in your browser: .heif and .heic photos from phones, and .hif files from cameras. Free, no sign-up, nothing uploaded, up to 30 at a time.",
    h1="HEIF to JPG converter",
    sub="Turn HEIF images into JPGs that open everywhere. Works with .heif, .heic and .hif files. Free, and your files never leave your device.",
    drop="Drop HEIF images here",
    sample=True,
    body="""
## How to convert HEIF to JPG

1. **Add your files.** Drop .heif, .heic or .hif files (or a whole folder) on the box above, or click **Choose files**.
2. **Keep JPG selected** and pick a quality. **High** suits almost everyone.
3. **Download** each JPG, or click **Download all (ZIP)** for the whole batch.

Everything happens in your browser. The first file takes a moment while the decoder loads (about 3 MB, only once).

## HEIF, HEIC and HIF: what's the difference?

**HEIF** (High Efficiency Image File Format) is the standard. The other names are flavours of it:

| Extension | Where it usually comes from | Works here? |
|---|---|---|
| **.heic** | iPhone and iPad photos, and many Android phones with a "high efficiency" photo setting | Yes |
| **.heif** | Some Android phones and apps, and other software that saves the standard name | Yes |
| **.hif** | Cameras that shoot HEIF, such as recent Canon, Sony and Fujifilm models | Usually |

So a HEIF to JPG converter and a [HEIC to JPG converter](/heic-to-jpg) do the same job: unpack the HEIF image and save it as a JPG, which every phone, PC, website and printer can open.

## Camera HEIF files (.hif)

Cameras often save HEIF in **10-bit colour**, sometimes as **HDR**. JPG is an 8-bit, non-HDR format, so:

- Standard (non-HDR) .hif files usually convert cleanly.
- HDR shots can look flatter or darker as JPG, because JPG can't hold the extra brightness range. For HDR photos, your camera maker's own software gives the best result.

## Converting lots of HEIF files on Windows

The online converter does up to 30 files per batch and removes photo details such as the date taken, for privacy. If you have whole folders of HEIF photos on a Windows PC, **[Offline Photo Converter](/windows-app)** converts every file in a folder and its subfolders, keeps the date taken and camera info, adds **Convert to JPG** to the right-click menu and works offline. Your first 20 photos are free.

## Tips

- **Rotation** is fixed automatically, so portrait photos stay portrait.
- **Colours:** wide-gamut images are converted to standard sRGB, which is what JPG viewers expect.
- **Smaller files:** choose **1920 px** to get JPGs under about 1 MB for email.
""",
    faq=[
        ("How do I convert HEIF to JPG for free?", "Drop the HEIF files on the converter at the top of this page and click Download. It's free, needs no account, and the files are converted in your browser without being uploaded."),
        ("Is HEIF the same as HEIC?", "Almost. HEIF is the file format standard, and HEIC is the name Apple and many phones use for HEIF images compressed with HEVC. Both convert to JPG the same way here."),
        ("Can I convert .hif files from my Canon, Sony or Fujifilm camera?", "Usually, yes. Standard .hif files convert to JPG here. HDR shots may look flatter as JPG, because JPG can't store HDR brightness."),
        ("Can Windows open HEIF files?", "Only after you install Microsoft's HEIF Image Extensions and HEVC Video Extensions. Converting to JPG avoids that: see [How to open HEIC files on Windows](/open-heic-files-on-windows)."),
        ("Does converting HEIF to JPG lose quality?", "At High or Maximum quality the difference is invisible for normal photos. JPG files are usually a bit larger than the HEIF originals."),
        ("Are my files uploaded?", "No. The conversion runs on your own device, inside the browser, and nothing is sent to a server."),
    ],
),
dict(
    slug="png-to-jpg", nav="PNG to JPG", kind="tool", out="image/jpeg", src="PNG",
    title="PNG to JPG Converter: Free, Fast, No Upload",
    desc="Convert PNG to JPG free in your browser. Make screenshots and images up to 10x smaller. Transparent areas become white. No upload, no sign-up, batch up to 30 files.",
    h1="PNG to JPG converter",
    sub="Shrink PNG screenshots and images into small JPGs that every site accepts. Free, private, nothing uploaded.",
    drop="Drop PNG files here",
    body="""
## How to convert PNG to JPG

1. **Drop your PNG files** on the box above, or click **Choose files**. You can add up to 30 at once.
2. **Keep JPG selected.** Use **Smaller file** if the images are for email or a website.
3. **Download** each JPG, or click **Download all (ZIP)**.

## Why convert PNG to JPG?

PNG is a *lossless* format: it stores every pixel exactly. That's perfect for logos, icons and screenshots with sharp text, but it makes **photos** huge. A photo saved as PNG is often 5 to 10 times bigger than the same photo as a JPG that looks identical.

Convert PNG to JPG when:

- A website or form says the file is **too large** or only accepts JPG.
- You're emailing or messaging photos and want them to send quickly.
- A camera, phone or app saved photos as PNG and they're filling up your storage.

Keep PNG when the image has a **transparent background** (like a logo you'll place on a coloured background) or when it's mostly flat colours and text and must stay perfectly sharp.

## What happens to transparency?

JPG has no transparency. Transparent and semi-transparent areas are filled with **white**, which looks right on most documents and web pages. If you need to keep transparency but still want a smaller file, choose **WebP** instead: it supports transparency and is usually smaller than PNG.

## PNG vs JPG at a glance

| | PNG | JPG |
|---|---|---|
| Compression | Lossless | Lossy (adjustable) |
| Typical photo size (12 MP) | 15–25 MB | 2–4 MB |
| Transparency | Yes | No |
| Best for | Logos, icons, screenshots with text | Photos, social media, email |
| Opens everywhere | Yes | Yes |
""",
    faq=[
        ("How do I convert PNG to JPG without losing quality?", "Choose Maximum quality. Some loss is unavoidable because JPG is a lossy format, but at Maximum or High it can't be seen by eye. For screenshots with small text, High or Maximum keeps the text crisp."),
        ("Why is my PNG so large?", "PNG stores every pixel without lossy compression. That's ideal for graphics but very inefficient for photos. The same photo as a JPG is usually 5 to 10 times smaller."),
        ("What happens to the transparent background?", "JPG can't be transparent, so transparent areas become white. Choose PNG or WebP output if you need to keep transparency."),
        ("Is this PNG to JPG converter free and safe?", "Yes. It's free with no sign-up or watermark, and the conversion happens in your browser, so your images are never uploaded."),
        ("Can I convert many PNG files at once?", "Yes, up to 30 per batch, downloaded together as a ZIP. Add another batch whenever you like."),
        ("How do I convert PNG to JPG on Windows without a website?", "Open the PNG in Paint, then choose File → Save as → JPEG picture. For many files at once, Offline Photo Converter for Windows converts whole folders."),
    ],
),
dict(
    slug="webp-to-jpg", nav="WebP to JPG", kind="tool", out="image/jpeg", src="WebP",
    title="WebP to JPG Converter: Free & Private (No Upload)",
    desc="Convert WebP images to JPG in your browser so they open in any app or upload form. Free, unlimited, no sign-up, nothing uploaded. Batch convert and download as ZIP.",
    h1="WebP to JPG converter",
    sub="Saved an image from a website and got a .webp file? Turn it into a JPG that opens everywhere, free and without uploading.",
    drop="Drop WebP images here",
    body="""
## How to convert WebP to JPG

1. **Drop the .webp files** on the box above, or click **Choose files** (up to 30 at a time).
2. **Keep JPG selected**, or pick PNG if the image has a transparent background.
3. **Download** the JPGs one by one or all together as a ZIP.

## Why do images save as WebP?

WebP is an image format made by Google in 2010. Websites love it because WebP images are around 25–35% smaller than JPGs of the same quality, so pages load faster. Most big sites now serve WebP to any browser that supports it. That's why **Save image as…** often gives you a .webp file even when the picture looked like a normal photo.

The problem starts when you try to use that file elsewhere. Some older photo editors, many online upload forms, printing services and some messaging apps still don't accept WebP. Converting to JPG fixes that in one step.

## WebP to JPG or WebP to PNG?

- **JPG** for photos. Smaller files, and accepted everywhere.
- **PNG** for logos, icons, stickers and anything with a **transparent background**. JPG would fill transparent areas with white.

Animated WebP files are converted using their first frame.

## Avoid getting WebP in the first place

If you only need one image, many browsers let you copy it (**right-click → Copy image**) and paste it straight into Word, Paint or an email, which avoids the .webp file entirely. For images you've already saved, or a whole folder of them, use the converter above.
""",
    faq=[
        ("How do I convert WebP to JPG for free?", "Drop the WebP files on this page and download the JPGs. It's free, with no sign-up and no daily limit, and the conversion happens in your browser."),
        ("Why can't I open WebP files?", "Some programs, especially older photo editors and some upload forms, don't support WebP. Windows 10 and 11 can usually show WebP in Photos and Paint, but other apps may not. Converting to JPG makes the image open everywhere."),
        ("Does converting WebP to JPG reduce quality?", "Very slightly, because both are lossy formats. At High quality the difference isn't visible. The JPG will usually be a bit larger than the WebP."),
        ("What happens to transparent WebP images?", "Converted to JPG, transparent areas become white. Choose PNG output to keep the transparency."),
        ("Can I convert animated WebP to JPG?", "Yes, but only the first frame is kept, because JPG can't animate."),
        ("Are my WebP files uploaded?", "No. Everything happens inside your browser, so the images stay on your device."),
    ],
),
dict(
    slug="jpg-to-png", nav="JPG to PNG", kind="tool", out="image/png", src="JPG",
    title="JPG to PNG Converter: Free Online, No Upload",
    desc="Convert JPG to PNG free in your browser. Lossless PNG output for editing, design and apps that need PNG. No upload, no sign-up, batch convert up to 30 images.",
    h1="JPG to PNG converter",
    sub="Save JPG images as lossless PNG files for editing, design tools and apps that require PNG. Free and private: nothing is uploaded.",
    drop="Drop JPG images here",
    body="""
## How to convert JPG to PNG

1. **Drop your JPG or JPEG files** on the box above, or click **Choose files**.
2. **PNG is already selected.** PNG is lossless, so there's no quality setting.
3. **Download** the PNG files, or click **Download all (ZIP)**.

## When should you convert JPG to PNG?

- **You'll edit the image several times.** Every time a JPG is saved, it's compressed again and loses a little detail. PNG doesn't, so it's a better working format for repeated edits.
- **An app, template or website asks for PNG.** Some design tools, print-on-demand sites and app stores require PNG.
- **You'll add transparency later.** PNG supports transparent backgrounds. Converting doesn't remove the background on its own, but it gives you a file that can hold transparency once you erase the background in an editor.

## Will PNG make my image better?

No. Converting a JPG to PNG keeps the image exactly as it is now. Any JPG compression already in the picture stays. What PNG adds is that **no further quality is lost** from here on.

Expect the PNG to be **larger**, often 3 to 8 times larger for photos, because PNG doesn't throw away any data. If you only need a smaller file, [PNG to JPG](/png-to-jpg) is the conversion you want instead.

## JPG vs PNG

| | JPG | PNG |
|---|---|---|
| Quality loss when saving | Yes, a little each time | None |
| File size for photos | Small | Large |
| Transparency | No | Yes |
| Best for | Sharing photos | Editing, graphics, screenshots |
""",
    faq=[
        ("How do I convert JPG to PNG for free?", "Drop the JPG files on this page and download the PNGs. It's free, with no sign-up, no watermark and no upload."),
        ("Does converting JPG to PNG improve quality?", "No. The PNG looks exactly like the JPG. It just stops any further loss, because PNG is lossless."),
        ("Why is the PNG so much bigger than the JPG?", "PNG keeps every pixel without lossy compression, so photos take much more space. That's normal."),
        ("Does JPG to PNG make the background transparent?", "Not by itself. The PNG can hold transparency, but the background stays as it is until you remove it in an image editor."),
        ("Is JPEG the same as JPG?", "Yes. .jpg and .jpeg are the same format; the shorter extension dates from old Windows versions that allowed only three letters."),
    ],
),
dict(
    slug="avif-to-jpg", nav="AVIF to JPG", kind="tool", out="image/jpeg", src="AVIF",
    title="AVIF to JPG Converter: Free, Works in Your Browser",
    desc="Convert AVIF images to JPG or PNG free, right in your browser. No upload, no sign-up. Fix AVIF files that won't open in Windows, Photoshop or upload forms.",
    h1="AVIF to JPG converter",
    sub="Turn .avif images into JPGs that open in every app and upload form. Free, private, nothing uploaded.",
    drop="Drop AVIF images here",
    body="""
## How to convert AVIF to JPG

1. **Drop the .avif files** on the box above, or click **Choose files**.
2. **Keep JPG**, or choose PNG for images with transparency.
3. **Download** the converted files or a ZIP of all of them.

AVIF decoding uses your browser's built-in support, available in current Chrome, Edge, Firefox and Safari (version 16 and later). If your browser is older, the page tells you.

## What is AVIF?

AVIF (AV1 Image File Format) is a newer image format based on the AV1 video codec, published in 2019. It compresses even better than WebP and HEIC: an AVIF photo can be about half the size of a similar-looking JPG. Large websites and image CDNs serve AVIF to browsers that support it, which is why you may end up with .avif files when saving images from the web. Some Android phones and cameras can also save AVIF.

Support outside browsers is still patchy. Windows Photos and Paint need the AV1 Video Extension, older Photoshop versions can't open AVIF, and many upload forms reject it. Converting to JPG solves all of these.

## Will the JPG be larger?

Usually, yes. AVIF is one of the most efficient formats there is, so the same picture as a JPG takes more space. Use **Smaller file** or a smaller **Size** if you need to keep files light.
""",
    faq=[
        ("How do I open an AVIF file?", "Any current browser can open AVIF: drag the file into a Chrome, Edge, Firefox or Safari window. To use it in other apps, convert it to JPG on this page."),
        ("Why won't my AVIF file open in Windows?", "Windows' Photos and Paint need Microsoft's free AV1 Video Extension to read AVIF. Converting to JPG avoids the need for any extension."),
        ("Is AVIF better than JPG?", "For file size, yes: AVIF is often about half the size at similar quality. For compatibility, JPG is far better, which is why people convert."),
        ("Can I convert AVIF to PNG?", "Yes. Choose PNG above the file list. PNG keeps transparency if the AVIF has any."),
        ("Is the AVIF converter free and private?", "Yes. It's free, with no sign-up, and the conversion runs inside your browser, so files aren't uploaded."),
    ],
),
dict(
    slug="heic-to-png", nav="HEIC to PNG", kind="tool", out="image/png", src="HEIC",
    title="HEIC to PNG Converter: Free, Private, No Upload",
    desc="Convert iPhone HEIC photos to lossless PNG in your browser. Free, no sign-up, nothing uploaded. Batch convert up to 30 photos and download as a ZIP.",
    h1="HEIC to PNG converter",
    sub="Convert iPhone HEIC photos to lossless PNG files for editing and design. Free, and your photos never leave your device.",
    drop="Drop HEIC photos here",
    sample=True,
    body="""
## How to convert HEIC to PNG

1. **Drop your HEIC photos** on the box above (up to 30 at a time), or click **Choose files**.
2. **PNG is already selected.**
3. **Download** each PNG, or all of them as a ZIP.

## HEIC to PNG or HEIC to JPG?

Most people should choose **[HEIC to JPG](/heic-to-jpg)**. JPGs are a fraction of the size and open everywhere.

Choose **PNG** when:

- You'll **edit** the photo many times and don't want each save to lose detail.
- A design tool, template or print service **requires PNG**.
- You're cutting out the subject and need a file that **can hold transparency** later.

Be aware that PNG files of photos are big. A 12-megapixel iPhone photo is typically **15–25 MB** as PNG, compared with 2–4 MB as a JPG. Use the **Size** option to scale down if you don't need full resolution.

## Does HEIC to PNG keep the original quality?

Yes, as closely as possible. PNG is lossless, so the decoded HEIC image is saved without any further compression. Colours are converted from the iPhone's Display P3 range to standard sRGB, which is what nearly every app and screen expects.
""",
    faq=[
        ("Is HEIC to PNG lossless?", "The PNG step is lossless: the photo is saved exactly as decoded from the HEIC, with no new compression."),
        ("Why are my PNG files so big?", "PNG doesn't use lossy compression, so photos take a lot of space. Choose JPG output or a smaller Size if you need smaller files."),
        ("Can I convert HEIC to PNG with a transparent background?", "HEIC photos from a camera don't have transparency, so the PNG won't either. But the PNG can hold transparency once you remove the background in an editor."),
        ("Is this HEIC to PNG converter free?", "Yes, with no sign-up, no watermark and no daily limit. Up to 30 photos per batch."),
        ("Are my photos uploaded?", "No. The HEIC decoder runs in your browser, so the photos stay on your device."),
    ],
),
dict(
    slug="heic-to-pdf", nav="HEIC to PDF", kind="tool", out="application/pdf", src="HEIC", size="2560", quality="0.85",
    title="HEIC to PDF Converter: Combine iPhone Photos Free",
    desc="Convert HEIC photos to PDF in your browser: one page per photo, combined into a single PDF. Free, no sign-up, nothing uploaded. Ideal for documents and forms.",
    h1="HEIC to PDF converter",
    sub="Put iPhone HEIC photos into one PDF, one photo per page. Great for receipts, documents and forms. Free and private.",
    drop="Drop HEIC photos here",
    sample=True,
    body="""
## How to convert HEIC to PDF

1. **Drop your HEIC photos** on the box above, in the order you want the pages. You can add up to 30.
2. **PDF is already selected.** Each photo becomes one A4 page, turned to landscape for wide photos.
3. Click **Download PDF**. You get a single PDF with every photo in it.

By default, photos are scaled to 2560 pixels on the longest side at 85% quality. That's sharp enough to print on A4 or Letter paper while keeping the PDF a sensible size. Pick **Original** size if you need full resolution.

## When HEIC to PDF is useful

- **Documents photographed on an iPhone:** receipts, ID copies, signed forms, homework, whiteboards.
- **Upload forms that only accept PDF**, such as insurance claims, visa applications and job portals.
- **Sending several photos as one file** by email instead of a pile of attachments.

Already have JPG or PNG photos? Use [JPG to PDF](/jpg-to-pdf) instead; it works the same way.

## Tips

- **Page order** follows the order you add the photos. Add them one at a time, or name them so they sort correctly.
- **File too big for an upload form?** Change **Size** to 1920 or 1280 px, then click **Download PDF** again.
- **Need separate JPGs as well?** Switch to JPG above the list and download them too. The photos are converted again in a second or two.
""",
    faq=[
        ("How do I convert HEIC to PDF for free?", "Drop the HEIC photos on this page and click Download PDF. You get one PDF with a page for each photo. It's free, and nothing is uploaded."),
        ("Can I combine several HEIC photos into one PDF?", "Yes. That's what this page does: all the photos you add go into a single PDF, one per page."),
        ("What page size does the PDF use?", "A4. Each photo is fitted to the page with a small margin, and wide photos get a landscape page."),
        ("How do I make the PDF smaller?", "Choose a smaller Size (1920 or 1280 px) or Smaller file quality, then download again."),
        ("Can I convert HEIC to PDF on iPhone?", "Yes. Open this page in Safari, choose photos and tap Download PDF. The file goes to Downloads in the Files app. On the iPhone itself you can also select the photos, tap Share → Print, then tap the Share button on the print screen and choose Save to Files."),
        ("Are my photos uploaded to make the PDF?", "No. The PDF is built in your browser, so your photos stay on your device."),
    ],
),
dict(
    slug="jpg-to-pdf", nav="JPG to PDF", kind="tool", out="application/pdf", src="JPG", size="2560", quality="0.85",
    title="JPG to PDF Converter: Free, Private, No Upload",
    desc="Combine JPG, PNG, HEIC and WebP images into one PDF in your browser. One image per A4 page. Free, no sign-up, no watermark, nothing uploaded.",
    h1="JPG to PDF converter",
    sub="Combine JPGs, and any other images, into a single PDF, one image per page. Free, no watermark, nothing uploaded.",
    drop="Drop JPG images here",
    body="""
## How to convert JPG to PDF

1. **Drop your images** on the box above in the order you want the pages: JPG, PNG, HEIC, WebP and AVIF all work. Up to 30 images.
2. **PDF is already selected.** Each image gets its own A4 page, in portrait or landscape to match the image.
3. Click **Download PDF**.

## Why do it in your browser?

Images you turn into PDFs are often personal: ID cards, bank documents, contracts, medical forms. Most JPG to PDF websites upload them to a server to build the PDF. This one builds the PDF **on your device**, so those documents never leave it. There's also no watermark, no sign-up and no daily limit.

## Getting the size right

Upload forms often cap PDFs at 2, 5 or 10 MB. The defaults (2560 px, 85% quality) give about 0.5–1 MB per page for phone photos. If the PDF is still too large, set **Size** to 1920 or 1280 px and download again. For text documents, 1920 px is usually still perfectly readable.

## Other ways to make a PDF from JPGs

- **Windows:** select the images in File Explorer, right-click and choose **Print** (on Windows 11 it's under **Show more options**), then pick **Microsoft Print to PDF** as the printer.
- **Mac:** select the images in Finder, right-click and choose **Quick Actions → Create PDF**.
- **iPhone:** select photos in Photos, tap **Share → Print**, then tap the **Share** button on the print screen and choose **Save to Files**.

These are fine for a few images. The converter above is quicker when you want control over size and page order, or need the same result on any device.
""",
    faq=[
        ("How do I combine multiple JPGs into one PDF?", "Drop all the images on this page in the order you want them and click Download PDF. Each image becomes one page of a single PDF."),
        ("Is this JPG to PDF converter free?", "Yes. There's no fee, watermark, sign-up or daily limit."),
        ("Is it safe for ID cards and documents?", "Yes. The PDF is created inside your browser, so the images are never uploaded to a server."),
        ("Can I add PNG, HEIC or WebP images too?", "Yes. You can mix formats; every image is converted and placed on its own page."),
        ("How do I reduce the PDF file size?", "Choose a smaller Size, such as 1920 or 1280 px, or Smaller file quality, and download again."),
    ],
),
]
