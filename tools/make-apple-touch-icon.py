"""Generate the iOS home-screen icon.

    python tools/make-apple-touch-icon.py

Output
    public/favicon/apple-touch-icon.png  180x180  solid background (iOS paints
                                         transparency black) plus ~10% padding

The mark is taken from public/favicon/android-chrome-512x512.png and the
background colour is the --bg-0 token in public/style.css (dark palette).

The social image is generated separately: `npm run brand`.
"""
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
FAVICON = ROOT / "public" / "favicon"

# palette token (style.css :root, dark)
BG_0 = (10, 12, 16)


def main():
    size, pad = 180, 18
    icon = Image.new("RGB", (size, size), BG_0)
    mark = Image.open(FAVICON / "android-chrome-512x512.png").convert("RGBA")
    mark = mark.crop(mark.getchannel("A").getbbox())
    inner = size - pad * 2
    scale = min(inner / mark.width, inner / mark.height)
    mark = mark.resize((round(mark.width * scale), round(mark.height * scale)),
                       Image.LANCZOS)
    icon.paste(mark, ((size - mark.width) // 2, (size - mark.height) // 2), mark)
    icon.save(FAVICON / "apple-touch-icon.png", optimize=True)
    print("wrote public/favicon/apple-touch-icon.png", icon.size, icon.mode)


if __name__ == "__main__":
    main()
