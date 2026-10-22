import fitz
doc = fitz.open(r"C:\Users\us\Videos\saphen\pitch-santoto-emprende-2026.pdf")
for i, page in enumerate(doc):
    pix = page.get_pixmap(dpi=200)
    out = rf"C:\Users\us\Videos\saphen\pitch-slide-{i+1}.png"
    pix.save(out)
    print(f"Saved {out} ({pix.width}x{pix.height})")
doc.close()
