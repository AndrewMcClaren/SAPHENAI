# Rediseño de la slide 4 (27/10): problema, propuesta y diferencial con titulares cortos; pasos más claros.
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
NAVY=RGBColor(0,0x20,0x60); MAGENTA=RGBColor(0xB0,0x1E,0xC8); INK=RGBColor(0x1F,0x1F,0x1F)
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); s=p.slides[3]
for x in [x for x in s.shapes if x.shape_id in (14,15,19)]:
    x._element.getparent().remove(x._element)
def bloque(y,etiqueta,titular,detalle,name):
    tb=s.shapes.add_textbox(Inches(2.64),Inches(y),Inches(4.45),Inches(1.25)); tb.name=name
    tf=tb.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.TOP
    for j,(t,bold,size,color,after) in enumerate([(etiqueta,True,12,MAGENTA,2),(titular,True,18,NAVY,3),(detalle,False,13,INK,0)]):
        pa=tf.paragraphs[0] if j==0 else tf.add_paragraph(); pa.alignment=PP_ALIGN.LEFT; pa.space_after=Pt(after)
        r=pa.add_run(); r.text=t; r.font.name='Arial'; r.font.bold=bold; r.font.size=Pt(size); r.font.color.rgb=color
bloque(2.3,"EL PROBLEMA","Nadie se dedica a cumplir la ley","8 de cada 10 negocios tienen menos de 6 personas, y una multa puede llegar a $8,7 millones.","Bloque problema")
bloque(3.65,"LA PROPUESTA","Cumplir la ley, con un WhatsApp","SAPHEN avisa, pide las pruebas y arma la carpeta. La empresa solo responde.","Bloque propuesta")
bloque(5.0,"LO QUE NOS DIFERENCIA","Otros programas se llenan; SAPHEN trabaja solo","Busca la información donde ya están los trabajadores y cuesta la cuarta parte.","Bloque diferencial")
pasos={24:"SAPHEN avisa: “mañana vence la capacitación”",27:"El trabajador responde con una foto por WhatsApp",30:"SAPHEN la guarda con fecha y la revisa",33:"La carpeta de la empresa queda lista para la inspección"}
for x in s.shapes:
    if x.shape_id in pasos:
        r=x.text_frame.paragraphs[0].runs; r[0].text=pasos[x.shape_id]
        for extra in r[1:]: extra.text=''
        r[0].font.size=Pt(15)
p.save(f)
