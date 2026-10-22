"""Edit PPTX slides for Santoto Emprende pitch — consultant-first model."""
import sys, os, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import defusedxml.minidom as minidom

BASE = r"C:\Users\us\Videos\saphen\pptx-edit"

NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def load(path):
    return minidom.parse(path)


def save(doc, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(doc.toxml())


def find_shape(doc, shape_id):
    for sp in doc.getElementsByTagNameNS(NS_P, "sp"):
        nvs = sp.getElementsByTagNameNS(NS_P, "nvSpPr")
        if nvs:
            cnvs = nvs[0].getElementsByTagNameNS(NS_P, "cNvPr")
            if cnvs and cnvs[0].getAttribute("id") == str(shape_id):
                return sp
    return None


def clear_txbody(sp):
    bodies = sp.getElementsByTagNameNS(NS_P, "txBody")
    if not bodies:
        return None
    return bodies[0]


def make_paragraph(doc, text, bold=False, sz="1800", color_hex=None,
                   scheme_color=None, font="Calibri", lang="es-ES",
                   bullet=False, indent=None, marL=None):
    p = doc.createElementNS(NS_A, "a:p")

    pPr = doc.createElementNS(NS_A, "a:pPr")
    pPr.setAttribute("indent", str(indent) if indent else "0")
    pPr.setAttribute("lvl", "0")
    pPr.setAttribute("marL", str(marL) if marL else "0")
    pPr.setAttribute("marR", "0")
    pPr.setAttribute("rtl", "0")
    pPr.setAttribute("algn", "l")

    spcBef = doc.createElementNS(NS_A, "a:spcBef")
    spcPts1 = doc.createElementNS(NS_A, "a:spcPts")
    spcPts1.setAttribute("val", "0")
    spcBef.appendChild(spcPts1)
    pPr.appendChild(spcBef)

    spcAft = doc.createElementNS(NS_A, "a:spcAft")
    spcPts2 = doc.createElementNS(NS_A, "a:spcPts")
    spcPts2.setAttribute("val", "0")
    spcAft.appendChild(spcPts2)
    pPr.appendChild(spcAft)

    if bullet:
        buClr = doc.createElementNS(NS_A, "a:buClr")
        schClr = doc.createElementNS(NS_A, "a:schemeClr")
        schClr.setAttribute("val", "dk1")
        buClr.appendChild(schClr)
        pPr.appendChild(buClr)
        buSz = doc.createElementNS(NS_A, "a:buSzPts")
        buSz.setAttribute("val", sz)
        pPr.appendChild(buSz)
        buFont = doc.createElementNS(NS_A, "a:buFont")
        buFont.setAttribute("typeface", "Arial")
        pPr.appendChild(buFont)
        buChar = doc.createElementNS(NS_A, "a:buChar")
        buChar.setAttribute("char", "\u2022")
        pPr.appendChild(buChar)
    else:
        buNone = doc.createElementNS(NS_A, "a:buNone")
        pPr.appendChild(buNone)

    p.appendChild(pPr)

    if text:
        r = doc.createElementNS(NS_A, "a:r")
        rPr = doc.createElementNS(NS_A, "a:rPr")
        if bold:
            rPr.setAttribute("b", "1")
        rPr.setAttribute("lang", lang)
        rPr.setAttribute("sz", sz)

        fill = doc.createElementNS(NS_A, "a:solidFill")
        if color_hex:
            clr = doc.createElementNS(NS_A, "a:srgbClr")
            clr.setAttribute("val", color_hex)
        else:
            clr = doc.createElementNS(NS_A, "a:schemeClr")
            clr.setAttribute("val", scheme_color or "dk1")
        fill.appendChild(clr)
        rPr.appendChild(fill)

        for tag in ["latin", "ea", "cs", "sym"]:
            el = doc.createElementNS(NS_A, f"a:{tag}")
            el.setAttribute("typeface", font)
            rPr.appendChild(el)

        r.appendChild(rPr)
        t = doc.createElementNS(NS_A, "a:t")
        t.appendChild(doc.createTextNode(text))
        r.appendChild(t)
        p.appendChild(r)

    return p


def make_mixed_paragraph(doc, runs, sz="1800", color_hex=None,
                         scheme_color=None, font="Calibri",
                         bullet=False, indent=None, marL=None):
    """runs = [(text, bold), ...]"""
    p = doc.createElementNS(NS_A, "a:p")
    pPr = doc.createElementNS(NS_A, "a:pPr")
    pPr.setAttribute("indent", str(indent) if indent else "0")
    pPr.setAttribute("lvl", "0")
    pPr.setAttribute("marL", str(marL) if marL else "0")
    pPr.setAttribute("marR", "0")
    pPr.setAttribute("rtl", "0")
    pPr.setAttribute("algn", "l")
    spcBef = doc.createElementNS(NS_A, "a:spcBef")
    sp1 = doc.createElementNS(NS_A, "a:spcPts")
    sp1.setAttribute("val", "0")
    spcBef.appendChild(sp1)
    pPr.appendChild(spcBef)
    spcAft = doc.createElementNS(NS_A, "a:spcAft")
    sp2 = doc.createElementNS(NS_A, "a:spcPts")
    sp2.setAttribute("val", "0")
    spcAft.appendChild(sp2)
    pPr.appendChild(spcAft)

    if bullet:
        buClr = doc.createElementNS(NS_A, "a:buClr")
        schClr = doc.createElementNS(NS_A, "a:schemeClr")
        schClr.setAttribute("val", "dk1")
        buClr.appendChild(schClr)
        pPr.appendChild(buClr)
        buSz = doc.createElementNS(NS_A, "a:buSzPts")
        buSz.setAttribute("val", sz)
        pPr.appendChild(buSz)
        buFont = doc.createElementNS(NS_A, "a:buFont")
        buFont.setAttribute("typeface", "Arial")
        pPr.appendChild(buFont)
        buChar = doc.createElementNS(NS_A, "a:buChar")
        buChar.setAttribute("char", "\u2022")
        pPr.appendChild(buChar)
    else:
        buNone = doc.createElementNS(NS_A, "a:buNone")
        pPr.appendChild(buNone)

    p.appendChild(pPr)

    for text, bold in runs:
        r = doc.createElementNS(NS_A, "a:r")
        rPr = doc.createElementNS(NS_A, "a:rPr")
        if bold:
            rPr.setAttribute("b", "1")
        rPr.setAttribute("lang", "es-ES")
        rPr.setAttribute("sz", sz)
        fill = doc.createElementNS(NS_A, "a:solidFill")
        if color_hex:
            clr = doc.createElementNS(NS_A, "a:srgbClr")
            clr.setAttribute("val", color_hex)
        else:
            clr = doc.createElementNS(NS_A, "a:schemeClr")
            clr.setAttribute("val", scheme_color or "dk1")
        fill.appendChild(clr)
        rPr.appendChild(fill)
        for tag in ["latin", "ea", "cs", "sym"]:
            el = doc.createElementNS(NS_A, f"a:{tag}")
            el.setAttribute("typeface", font)
            rPr.appendChild(el)
        r.appendChild(rPr)
        t = doc.createElementNS(NS_A, "a:t")
        t.appendChild(doc.createTextNode(text))
        r.appendChild(t)
        p.appendChild(r)
    return p


def replace_txbody_content(sp, paragraphs):
    body = sp.getElementsByTagNameNS(NS_P, "txBody")
    if not body:
        return
    body = body[0]
    old_paras = body.getElementsByTagNameNS(NS_A, "p")
    for op in list(old_paras):
        body.removeChild(op)
    for para in paragraphs:
        body.appendChild(para)


# ── SLIDE 2: EL PROBLEMA ──────────────────────────────────────────────
print("Editing slide 2...")
doc2 = load(os.path.join(BASE, "ppt", "slides", "slide2.xml"))

# Shape 93 = title
sp93 = find_shape(doc2, 93)
replace_txbody_content(sp93, [
    make_paragraph(doc2, "EL PROBLEMA", bold=True, sz="4000",
                   color_hex="002060", font="Arial Black")
])

# Shape 94 = subtitle
sp94 = find_shape(doc2, 94)
replace_txbody_content(sp94, [
    make_paragraph(doc2, "(ETAPA DE IDEACI\u00d3N)", bold=True, sz="1800",
                   color_hex="002060", font="Arial")
])

# Shape 95 = body
sp95 = find_shape(doc2, 95)
replace_txbody_content(sp95, [
    make_mixed_paragraph(doc2, [
        ("En Colombia, ", False),
        ("1.7 millones de empresas ", True),
        ("est\u00e1n obligadas a cumplir el SG-SST (Res. 0312/2019). ", False),
        ("El 58% no cumple. ", True),
        ("Pero el problema no es la pyme: es el ", False),
        ("consultor SST ", True),
        ("que la atiende.", False),
    ], sz="1600"),
    make_paragraph(doc2, "", sz="1600"),
    make_mixed_paragraph(doc2, [
        ("Un consultor independiente maneja ", False),
        ("10-15 empresas ", True),
        ("y gasta el ", False),
        ("60% de su tiempo en papeleo: ", True),
        ("Excel, firmas, carpetas de Drive. Quiere crecer, pero no puede.", False),
    ], sz="1600"),
    make_paragraph(doc2, "", sz="1600"),
    make_mixed_paragraph(doc2, [
        ("Cada cliente que rechaza son ", False),
        ("$300,000/mes ", True),
        ("que deja de ganar. Y si llega una inspecci\u00f3n sorpresa, la evidencia no est\u00e1 lista: multas de hasta ", False),
        ("$42 millones ", True),
        ("para la pyme y la reputaci\u00f3n del consultor destruida.", False),
    ], sz="1600"),
    make_paragraph(doc2, "", sz="1600"),
    make_mixed_paragraph(doc2, [
        ("El techo no es la demanda. Es el Excel.", True),
    ], sz="1800"),
])

# Shape 96 = URL — keep as is (YouTube link)

save(doc2, os.path.join(BASE, "ppt", "slides", "slide2.xml"))
print("  Slide 2 done.")


# ── SLIDE 3: LA SOLUCI\u00d3N + ODS ──────────────────────────────────────
print("Editing slide 3...")
doc3 = load(os.path.join(BASE, "ppt", "slides", "slide3.xml"))

# Shape 101 = title
sp101 = find_shape(doc3, 101)
replace_txbody_content(sp101, [
    make_paragraph(doc3, "LA SOLUCI\u00d3N", bold=True, sz="4000",
                   color_hex="002060", font="Arial Black")
])

# Shape 102 = subtitle
sp102 = find_shape(doc3, 102)
replace_txbody_content(sp102, [
    make_paragraph(doc3, "SAPHEN AI: EL EMPLEADO DIGITAL DEL CONSULTOR SST",
                   bold=True, sz="1800", color_hex="002060", font="Arial Black")
])

# Shape 103 = body
sp103 = find_shape(doc3, 103)
replace_txbody_content(sp103, [
    make_mixed_paragraph(doc3, [
        ("SaphenAI automatiza la evidencia, alertas de vencimiento y documentaci\u00f3n de ", False),
        ("TODAS ", True),
        ("las empresas del consultor. El operario solo responde por ", False),
        ("WhatsApp", True),
        (": cero apps, cero curva de aprendizaje.", False),
    ], sz="1600"),
    make_paragraph(doc3, "", sz="1200"),
    make_mixed_paragraph(doc3, [
        ("El consultor pasa de manejar 15 empresas a ", False),
        ("40-50, triplicando sus ingresos ", True),
        ("sin contratar a nadie. Costo: desde $350,000/mes. ", False),
        ("ROI: 7:1 a 19:1.", True),
    ], sz="1600"),
    make_paragraph(doc3, "", sz="1200"),
    make_mixed_paragraph(doc3, [
        ("ODS 8 (Trabajo decente): ", True),
        ("Protege a trabajadores de micropymes que hoy est\u00e1n desprotegidos.", False),
    ], sz="1400", bullet=True, indent="-285750", marL="285750"),
    make_paragraph(doc3, "", sz="800"),
    make_mixed_paragraph(doc3, [
        ("ODS 16 (Instituciones s\u00f3lidas): ", True),
        ("Reduce la informalidad normativa en empresas peque\u00f1as.", False),
    ], sz="1400", bullet=True, indent="-285750", marL="285750"),
    make_paragraph(doc3, "", sz="1200"),
    make_paragraph(doc3,
        "SaphenAI democratiza el cumplimiento que hoy solo est\u00e1 al alcance de grandes corporaciones.",
        sz="1400"),
])

save(doc3, os.path.join(BASE, "ppt", "slides", "slide3.xml"))
print("  Slide 3 done.")


# ── SLIDE 4: MERCADO + TRACCI\u00d3N + VISI\u00d3N ───────────────────────────
print("Editing slide 4...")
doc4 = load(os.path.join(BASE, "ppt", "slides", "slide4.xml"))

# Shape 108 = title
sp108 = find_shape(doc4, 108)
replace_txbody_content(sp108, [
    make_paragraph(doc4, "MERCADO, TRACCI\u00d3N Y VISI\u00d3N",
                   bold=True, sz="4000", color_hex="002060", font="Arial Black")
])

# Shape 109 = section 1 (was "Problema del Mercado")
sp109 = find_shape(doc4, 109)
replace_txbody_content(sp109, [
    make_paragraph(doc4, "1. Mercado:", bold=True, sz="1400",
                   color_hex="002060", font="Arial"),
    make_mixed_paragraph(doc4, [
        ("~10,000 consultores SST independientes ", True),
        ("en Colombia. Cada consultor trae 15-30 empresas. Modelo consultor-first: 50 consultores = 750+ empresas en plataforma. ", False),
        ("Oportunidad: $84,000M COP/a\u00f1o.", True),
    ], sz="1400", color_hex="002060", font="Arial"),
])

# Shape 110 = section 2 (was "Propuesta de Valor")
sp110 = find_shape(doc4, 110)
replace_txbody_content(sp110, [
    make_paragraph(doc4, "2. Tracci\u00f3n:", bold=True, sz="1400",
                   color_hex="002060", font="Arial"),
    make_mixed_paragraph(doc4, [
        ("Prototipo funcional ", True),
        ("desplegado en saphenai.lovable.app. Flujos de WhatsApp, generaci\u00f3n de evidencia y dashboard de cumplimiento operativos. ", False),
        ("2 consultoras SST ya comprometieron pilotos. ", True),
        ("318 tests pasando en producci\u00f3n.", False),
    ], sz="1400", color_hex="002060", font="Arial"),
])

# Shape 111 = section 3 (was "Prototipo")
sp111 = find_shape(doc4, 111)
replace_txbody_content(sp111, [
    make_paragraph(doc4, "3. Visi\u00f3n:", bold=True, sz="1400",
                   color_hex="002060", font="Arial"),
    make_mixed_paragraph(doc4, [
        ("SAPHEN se convertir\u00e1 en el ", False),
        ("cerebro operativo de la micropyme colombiana. ", True),
        ("Empezamos por cumplimiento SST, pero la plataforma crece hacia tributario, laboral y operaciones. Cada mes que la empresa usa SAPHEN, el sistema sabe m\u00e1s de ella. ", False),
        ("M\u00e1s datos, m\u00e1s valor, m\u00e1s dif\u00edcil irse.", True),
    ], sz="1400", color_hex="002060", font="Arial"),
])

save(doc4, os.path.join(BASE, "ppt", "slides", "slide4.xml"))
print("  Slide 4 done.")


# ── REMOVE SLIDE 5 from presentation.xml ──────────────────────────────
print("Removing slide 5 from presentation...")
pres_path = os.path.join(BASE, "ppt", "presentation.xml")
doc_pres = load(pres_path)

sld_id_lst = doc_pres.getElementsByTagNameNS(NS_P, "sldIdLst")[0]
sld_ids = sld_id_lst.getElementsByTagNameNS(NS_P, "sldId")
for sid in sld_ids:
    if sid.getAttribute("id") == "260":  # slide 5
        sld_id_lst.removeChild(sid)
        print("  Removed sldId 260 (slide 5) from presentation.xml")
        break

save(doc_pres, pres_path)
print("  presentation.xml saved.")


# ── RE-ZIP ─────────────────────────────────────────────────────────────
import zipfile

out_pptx = os.path.join(BASE, "..", "pitch-santoto-emprende-2026.pptx")
print(f"Creating {out_pptx}...")

with zipfile.ZipFile(out_pptx, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, dirs, files in os.walk(BASE):
        for fn in files:
            if fn == "edit_slides.py":
                continue
            full = os.path.join(root, fn)
            arcname = os.path.relpath(full, BASE)
            zf.write(full, arcname)

print(f"Done! Output: {out_pptx}")
