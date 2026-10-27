# Slide 4 (27/10, versión "el asistente que crece"): problema y propuesta en positivo, y a la derecha cómo crece SAPHEN.
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
NAVY=RGBColor(0,0x20,0x60); MAGENTA=RGBColor(0xB0,0x1E,0xC8); INK=RGBColor(0x1F,0x1F,0x1F); WHITE=RGBColor(255,255,255)
LIGHT=RGBColor(0xEE,0xF0,0xFB)
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); s=p.slides[3]
def por_nombre(n): return [x for x in s.shapes if x.name==n][0]
def textos(n,ts):
    for pa,t in zip(por_nombre(n).text_frame.paragraphs,ts): pa.runs[0].text=t
textos('Bloque problema',["EL PROBLEMA","Un laberinto de normas","Seguridad laboral, contratos, nómina e impuestos, sin nadie que guíe al emprendedor."])
textos('Bloque propuesta',["LA PROPUESTA","Un asistente desde el primer día","Avisa qué hacer y cuándo, recoge las pruebas por WhatsApp y organiza todo."])
textos('Bloque diferencial',["LO QUE NOS DIFERENCIA","No hay que llenar nada","SAPHEN va a buscar la información por WhatsApp: sin instalar nada ni aprender un programa nuevo."])
for x in [x for x in s.shapes if 22<=x.shape_id<=33]:
    x._element.getparent().remove(x._element)
por_nombre('Titulo prototipo').text_frame.paragraphs[0].runs[0].text='CÓMO CRECE SAPHEN'
def box(x,y,w,h,paras,fill,name,align=PP_ALIGN.LEFT):
    b=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h)); b.name=name
    b.fill.solid(); b.fill.fore_color.rgb=fill; b.line.fill.background(); b.shadow.inherit=False; b.adjustments[0]=0.1
    tf=b.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    for k in ('margin_left','margin_right'): setattr(tf,k,Inches(0.25))
    for j,(t,bold,size,color,after) in enumerate(paras):
        pa=tf.paragraphs[0] if j==0 else tf.add_paragraph(); pa.alignment=align; pa.space_after=Pt(after)
        r=pa.add_run(); r.text=t; r.font.name='Arial'; r.font.bold=bold; r.font.size=Pt(size); r.font.color.rgb=color
etapas=[("HOY · PROTOTIPO FUNCIONAL","Seguridad laboral","Avisos, pruebas por WhatsApp y carpeta lista para la inspección",LIGHT,NAVY),
        ("PRÓXIMO","Contratos, nómina e impuestos","El mismo asistente para las demás obligaciones de la empresa",LIGHT,NAVY),
        ("VISIÓN","El asistente legal de toda empresa","Que cada emprendimiento nazca y crezca en regla",NAVY,WHITE)]
for k,(e,t,d,fill,col) in enumerate(etapas):
    box(7.3,1.35+k*1.38,5.3,1.2,[(e,True,11,MAGENTA if fill==LIGHT else RGBColor(0xE5,0x9C,0xF2),2),(t,True,19,col,2),(d,False,12,col if fill!=LIGHT else INK,0)],fill,f'Etapa {k+1}')
    if k<2:
        a=s.shapes.add_shape(MSO_SHAPE.DOWN_ARROW,Inches(9.8),Inches(1.35+k*1.38+1.21),Inches(0.3),Inches(0.16)); a.name=f'Flecha etapa {k+1}'
        a.fill.solid(); a.fill.fore_color.rgb=RGBColor(0x9A,0xA3,0xC8); a.line.fill.background()
box(7.3,5.55,5.3,0.7,[("Un solo WhatsApp para estar en regla",True,17,WHITE,0)],MAGENTA,'Lema',align=PP_ALIGN.CENTER)
p.save(f)
