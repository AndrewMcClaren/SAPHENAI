import sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

SRC = r"C:\Users\us\Videos\saphen\plantilla-santoto\PRESENTACION-MULTICAMPUS.pptx"
OUT = sys.argv[1]

NAVY = RGBColor(0x00, 0x20, 0x60)
MAGENTA = RGBColor(0xB0, 0x1E, 0xC8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0x1F, 0x1F, 0x1F)
MUTED = RGBColor(0x55, 0x5B, 0x6E)
LIGHT = RGBColor(0xD9, 0xDE, 0xF5)

prs = Presentation(SRC)
S = prs.slides


def shape(slide, sid):
    for sh in slide.shapes:
        if sh.shape_id == sid:
            return sh
    raise KeyError(sid)


def write(sh, paras, anchor=None, autofit_off=True):
    """paras: list of dicts {runs:[(text, bold, size, color)], align, space_after}"""
    tf = sh.text_frame
    tf.clear()
    tf.word_wrap = True
    if anchor:
        tf.vertical_anchor = anchor
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = p.get("align", PP_ALIGN.LEFT)
        if "space_after" in p:
            para.space_after = Pt(p["space_after"])
        for text, bold, size, color in p["runs"]:
            r = para.add_run()
            r.text = text
            f = r.font
            f.name = "Arial"
            f.bold = bold
            f.size = Pt(size)
            f.color.rgb = color
    return tf


def P(*runs, align=PP_ALIGN.LEFT, space_after=None):
    d = {"runs": list(runs), "align": align}
    if space_after is not None:
        d["space_after"] = space_after
    return d


def move(sh, x, y, w, h):
    sh.left, sh.top, sh.width, sh.height = Inches(x), Inches(y), Inches(w), Inches(h)


def textbox(slide, x, y, w, h, paras, name, anchor=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tb.name = name
    write(tb, paras, anchor=anchor)
    return tb


def remove(slide, sh):
    el = sh._element
    rids = [v for k, v in el.xpath(".//@r:embed|.//@r:id|.//@r:link")] if False else el.xpath(".//@r:embed|.//@r:id|.//@r:link")
    el.getparent().remove(el)
    for rid in rids:
        try:
            slide.part.drop_rel(str(rid))
        except Exception:
            pass


def badge(slide, x, y, d, label, fill, color, name):
    """Círculo numerado propio (reemplaza los íconos SVG de la plantilla, que no traen imagen de respaldo)."""
    c = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    c.name = name
    c.fill.solid(); c.fill.fore_color.rgb = fill
    c.line.fill.background()
    c.shadow.inherit = False
    write(c, [P((label, True, 16 if d >= 0.5 else 12, color), align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
    c.text_frame.margin_left = c.text_frame.margin_right = 0
    c.text_frame.margin_top = c.text_frame.margin_bottom = 0
    return c


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# ---------- Slide 1: portada ----------
s = S[0]
write(shape(s, 4), [
    P(("SAPHEN AI", True, 32, WHITE)),
    P(("ETAPA DE IDEACIÓN", True, 20, WHITE)),
])
write(shape(s, 5), [P(("Andres Felipe Parada Orozco · Fundador", False, 14, WHITE))])
move(shape(s, 5), 1.00, 6.69, 6.5, 0.34)
notes(s, "10 s · Soy Andrés Parada, de SAPHEN AI. Una consultora de seguridad laboral me dijo: para el Ministerio, lo que no está documentado no existe.")

# ---------- Slide 2: describe tu idea ----------
s = S[1]
_t = shape(s, 4).text_frame.paragraphs[0].runs  # título de la plantilla (letra inicial + resto)
_t[0].text = "Q"
_t[1].text = "UÉ ES SAPHEN AI"
write(shape(s, 5), [P(("(ETAPA DE IDEACIÓN)", True, 18, NAVY))])
body = shape(s, 6)
move(body, 2.37, 2.15, 8.4, 3.9)
write(body, [
    P(("Cumplimiento normativo automatizado con IA", True, 24, NAVY), space_after=14),
    P(("Empezamos por la seguridad y salud en el trabajo (SG-SST) de todas las empresas del consultor: SAPHEN les pide las pruebas a los trabajadores por WhatsApp, las guarda con fecha y deja la carpeta de cada empresa lista para la inspección.", False, 18, INK), space_after=12),
    P(("Para quién: ", True, 18, NAVY), ("el consultor de seguridad laboral que atiende varias empresas pequeñas.", False, 18, INK), space_after=12),
    P(("Etapa: ", True, 18, NAVY), ("idea en estructuración, con prototipo funcional y sin ingresos.", False, 18, INK)),
])
vid = shape(s, 2)
move(vid, 0.44, 6.85, 9.5, 0.45)
tf = write(vid, [P(("Video de postulación: ", True, 14, NAVY), ("https://youtu.be/qIczj7hrNy8", False, 14, NAVY))])
tf.paragraphs[0].runs[1].hyperlink.address = "https://youtu.be/qIczj7hrNy8"
notes(s, "18 s · SAPHEN quiere que cumplir las normas laborales deje de ser papeleo. Empezamos por la seguridad laboral, obligatoria desde el primer empleado: pedimos las pruebas a cada trabajador por WhatsApp, las guardamos con fecha y dejamos la carpeta lista. Hoy es un prototipo funcional.")

# ---------- Slide 3: ODS ----------
s = S[2]
b = shape(s, 29)
move(b, 3.54, 1.83, 8.7, 2.3)
write(b, [
    P(("ODS 8 · Trabajo decente y crecimiento económico", True, 20, NAVY), space_after=8),
    P(("Meta 8.8: ", True, 16, NAVY), ("proteger los derechos laborales y promover entornos de trabajo seguros.", False, 16, INK), space_after=8),
    P(("SAPHEN lleva la seguridad laboral a las empresas pequeñas, que casi nunca tienen a alguien dedicado a ella.", False, 16, INK)),
])
for sid in (30, 31):
    remove(s, shape(s, sid))
badge(s, 2.80, 4.575, 0.6, "1", NAVY, WHITE, "Icono 1")
badge(s, 2.80, 5.425, 0.6, "2", NAVY, WHITE, "Icono 2")
c1 = shape(s, 27)
move(c1, 3.54, 4.50, 3.6, 0.75)
write(c1, [P(("Pruebas desde el celular del trabajador, sin parar el trabajo", True, 14, NAVY))], anchor=MSO_ANCHOR.MIDDLE)
c2 = shape(s, 28)
move(c2, 3.54, 5.35, 3.6, 0.75)
write(c2, [P(("Pruebas que protegen a la empresa y al trabajador", True, 14, NAVY))], anchor=MSO_ANCHOR.MIDDLE)
c3 = shape(s, 26)
move(c3, 7.60, 4.35, 4.6, 1.9)
write(c3, [
    P(("~80%", True, 54, MAGENTA)),
    P(("del empleo del país está en las micro, pequeñas y medianas empresas", True, 16, NAVY), space_after=4),
    P(("Acopi y Anif, citados por La República", False, 11, MUTED)),
])
notes(s, "12 s · Aportamos al objetivo 8 de la ONU: trabajo seguro. Las empresas pequeñas generan cerca del 80% del empleo y casi nunca tienen a alguien dedicado a la seguridad laboral.")

# ---------- Slide 4: problema, propuesta, prototipo ----------
s = S[3]
remove(s, shape(s, 4))        # gráfica de ejemplo "Serie1"
remove(s, shape(s, 5))        # "TEXTO COMPLEMENTARIO" de la gráfica
move(shape(s, 7), 2.64, 1.55, 4.2, 0.77)
items = [
    (14, 2.45, "El problema. ", "Toda empresa con un empleado debe tener un sistema de seguridad laboral (SG-SST). En un estudio de 28 empresas, cumplían solo el 42%."),
    (15, 3.95, "Propuesta de valor. ", "La IA ya escribe documentos; nadie consigue las pruebas. SAPHEN las pide por WhatsApp."),
    (19, 5.15, "Diferencial. ", "Ninguno de 8 competidores junta varias empresas, WhatsApp y carpeta para imprimir."),
]
for sid, y, label, text in items:
    sh = shape(s, sid)
    move(sh, 2.64, y, 4.25, 1.15)
    write(sh, [P((label, True, 16, NAVY), (text, False, 16, INK))])

textbox(s, 2.64, 6.45, 4.6, 0.35, [P(("Fuente del 42%: García-Carreño y otros, U. Santo Tomás, 2020.", False, 10, MUTED))], "Fuentes problema")
textbox(s, 7.30, 0.70, 5.3, 0.5, [P(("PROTOTIPO: ASÍ FUNCIONA", True, 18, NAVY))], "Titulo prototipo")
steps = [
    "El consultor programa la tarea: capacitación, examen o inspección",
    "SAPHEN le escribe al trabajador por WhatsApp",
    "El trabajador responde con una foto o un documento",
    "SAPHEN lo archiva con fecha y la carpeta queda lista para la inspección",
]
y0, step_h, gap = 1.35, 1.05, 0.22
for i, txt in enumerate(steps):
    y = y0 + i * (step_h + gap)
    card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.30), Inches(y), Inches(5.3), Inches(step_h))
    card.name = f"Paso {i+1}"
    card.adjustments[0] = 0.18
    card.fill.solid(); card.fill.fore_color.rgb = RGBColor(0xEE, 0xF1, 0xFB)
    card.line.fill.background()
    card.shadow.inherit = False
    circ = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(7.50), Inches(y + (step_h - 0.6) / 2), Inches(0.6), Inches(0.6))
    circ.name = f"Numero {i+1}"
    circ.fill.solid(); circ.fill.fore_color.rgb = MAGENTA if i == 3 else NAVY
    circ.line.fill.background()
    circ.shadow.inherit = False
    write(circ, [P((str(i + 1), True, 18, WHITE), align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
    circ.text_frame.margin_left = circ.text_frame.margin_right = 0
    textbox(s, 8.30, y, 4.15, step_h, [P((txt, False, 14, INK))], f"Texto paso {i+1}", anchor=MSO_ANCHOR.MIDDLE)
textbox(s, 7.30, 6.45, 5.3, 0.4, [P(("Prototipo funcional en saphen-ai.lovable.app", False, 11, MUTED))], "Pie prototipo")
notes(s, "46 s · Toda empresa con un empleado debe tener un sistema de seguridad laboral, pero en un estudio de la Santo Tomás las empresas cumplían, en promedio, solo el 42% de los requisitos. El consultor persigue fotos y firmas por WhatsApp y las sube a mano. Uno con 20 años me dijo que no pagaría, porque ya escribe sus documentos con inteligencia artificial. Tenía razón, y eso definió el producto: SAPHEN no escribe documentos; consigue las pruebas con fecha. Revisé ocho competidores y ninguno junta varias empresas por consultor, WhatsApp y la carpeta lista para imprimir. Así funciona: el trabajador manda la foto y SAPHEN la guarda con fecha.")

# ---------- Slide 5: mercado ----------
s = S[4]
for sid in (30, 31, 32):
    remove(s, shape(s, sid))  # fotos de ejemplo de la plantilla
for n, (sid, y) in enumerate([(14, 4.71), (16, 5.29), (22, 5.84)], start=1):
    remove(s, shape(s, sid))  # íconos SVG sin imagen de respaldo
    badge(s, 1.11, y, 0.44, str(n), WHITE, NAVY, f"Icono {n}")
write(shape(s, 9), [
    P(("DE MERCADO", True, 24, WHITE)),
    P(("(ETAPA DE IDEACIÓN: MERCADO OBJETIVO Y CÓMO LLEGAMOS)", True, 14, WHITE)),
])
bd = shape(s, 10)
move(bd, 1.11, 3.30, 7.0, 1.25)
write(bd, [P(("Le vendemos al consultor de seguridad laboral, no a la empresa. ", True, 16, WHITE), ("Foco inicial: técnicos y tecnólogos con licencia que atienden varias empresas pequeñas.", False, 16, WHITE))])
for sid, label, text in [
    (26, "Cómo llegamos: ", "LinkedIn y referidos entre consultores."),
    (28, "Cómo se compra: ", "demo por WhatsApp, configuramos 3 empresas y prueba de 2 semanas."),
    (29, "Precio: ", "desde $35.000 por empresa al mes (plan de 10 empresas)."),
]:
    sh = shape(s, sid)
    sh.width = Inches(6.9)
    write(sh, [P((label, True, 14, WHITE), (text, False, 14, WHITE))])
stats = [
    ("+170.000", "licencias en seguridad laboral expedidas en Colombia (MinSalud, 2013-2022)"),
    ("~10.000", "consultores independientes de seguridad laboral (estimación propia)"),
    ("8", "competidores revisados: ninguno junta varios clientes, WhatsApp y carpeta imprimible"),
]
for i, (num, lab) in enumerate(stats):
    y = 1.00 + i * 1.95
    textbox(s, 8.85, y, 3.9, 1.75, [
        P((num, True, 40, WHITE)),
        P((lab, False, 13, LIGHT)),
    ], f"Cifra {i+1}")
notes(s, "19 s · Le vendemos al consultor, no a la empresa. Hay más de 170.000 licencias en seguridad laboral; empezamos por técnicos y tecnólogos con varias empresas pequeñas. Llegamos por LinkedIn y recomendaciones, configuramos sus primeras tres empresas y cobraríamos desde 35.000 pesos por empresa al mes.")

# ---------- Slide 6: gracias ----------
s = S[5]
move(shape(s, 3), 1.00, 0.80, 1.37, 1.10)          # logo de la universidad
textbox(s, 1.00, 2.15, 5.6, 0.7, [P(("Buscamos", True, 32, WHITE))], "Titulo peticion")
asks = [
    (2.95, 0.55, "3 consultores para el piloto"),
    (3.65, 0.90, "Contactos con técnicos en seguridad laboral, con apoyo de la universidad"),
    (4.70, 0.90, "Capital semilla para un número oficial de WhatsApp"),
]
for n_, (y, h, txt) in enumerate(asks, start=1):
    badge(s, 1.00, y + 0.03, 0.44, str(n_), WHITE, NAVY, f"Peticion {n_}")
    textbox(s, 1.62, y, 4.9, h, [P((txt, False, 20, WHITE))], f"Texto peticion {n_}")
g = shape(s, 6)
move(g, 1.00, 5.75, 3.0, 0.6)
g.text_frame.paragraphs[0].runs[0].font.size = Pt(26)
textbox(s, 1.00, 6.35, 5.0, 0.4, [P(("saphen-ai.lovable.app", True, 14, WHITE))], "Enlace")
notes(s, "15 s · Buscamos tres consultores para el piloto, el apoyo de la universidad para conectarnos con técnicos en seguridad laboral y capital semilla para un número oficial de WhatsApp. El consultor asesora; SAPHEN consigue las pruebas.")

prs.save(OUT)
print("saved", OUT)
