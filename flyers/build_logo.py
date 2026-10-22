import sys, os
from PIL import Image, ImageFilter

src, out_dir = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
im = Image.open(src).convert("RGB")
W, H = im.size

bg = im.getpixel((40, 40))
print("background sample", "#%02x%02x%02x" % bg)

box = (int(W * 0.27), int(H * 0.15), int(W * 0.74), int(H * 0.84))
logo = im.crop(box)

px = logo.load()
w, h = logo.size
out = Image.new("RGBA", (w, h))
op = out.load()
for y in range(h):
    for x in range(w):
        r, g, b = px[x, y]
        d = max(abs(r - bg[0]), abs(g - bg[1]), abs(b - bg[2]))
        a = max(0, min(255, int((d - 6) * 255 / 70)))
        op[x, y] = (r, g, b, a)

bbox = out.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
pad = 24
out = out.crop((max(0, bbox[0] - pad), max(0, bbox[1] - pad), min(w, bbox[2] + pad), min(h, bbox[3] + pad)))
out.save(os.path.join(out_dir, "logo-transparent.png"))
print("logo size", out.size)

icon_h = int(out.size[1] * 0.755)
icon = out.crop((0, 0, out.size[0], icon_h))
ib = icon.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
icon = icon.crop((max(0, ib[0] - pad), max(0, ib[1] - pad), min(icon.size[0], ib[2] + pad), min(icon.size[1], ib[3] + pad)))
icon.save(os.path.join(out_dir, "icon-transparent.png"))
print("icon size", icon.size)

solid = [p for p in out.getdata() if p[3] > 230]
solid.sort(key=lambda p: p[0] + p[1] + p[2])
n = len(solid)
for name, q in (("shadow", 0.15), ("mid", 0.5), ("light", 0.85), ("highlight", 0.98)):
    r, g, b, _ = solid[int(n * q)]
    print(f"copper_{name}", "#%02x%02x%02x" % (r, g, b))
