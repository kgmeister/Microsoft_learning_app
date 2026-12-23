"""Pictures for the banks, small enough to ship."""
import shutil

def shrink(src, dst):
    """Exhibits are tables and portal screenshots: 1100 px and 64 colours stay sharp at a fraction of the size."""
    from PIL import Image
    im = Image.open(src)
    if dst.suffix.lower() in (".jpg", ".jpeg"):
        im = im.convert("RGB")
        if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        im.save(dst, quality=82, optimize=True)
    else:
        bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im.convert("RGBA")); im = bg.convert("RGB")
        if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        im.quantize(64, dither=Image.Dither.NONE).save(dst, optimize=True)
    if dst.stat().st_size >= src.stat().st_size: shutil.copyfile(src, dst)
