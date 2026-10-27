# Rediseño de la slide 3 (27/10): tres cifras grandes en tarjetas y una franja con el ODS 8.
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
NAVY=RGBColor(0,0x20,0x60); MAGENTA=RGBColor(0xB0,0x1E,0xC8); WHITE=RGBColor(255,255,255)
LIGHT=RGBColor(0xEE,0xF0,0xFB); MUTED=RGBColor(0x55,0x5B,0x6E)
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); s=p.slides[2]
for x in [x for x in s.shapes if x.shape_id in (26,27,28,29,30,31)]:
    x._element.getparent().remove(x._element)
def box(x,y,w,h,paras,fill,shape=MSO_SHAPE.ROUNDED_RECTANGLE,anchor=MSO_ANCHOR.MIDDLE,align=PP_ALIGN.CENTER,name=None):
    b=s.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h))
    if fill is None: b.fill.background()
    else: b.fill.solid(); b.fill.fore_color.rgb=fill
    b.line.fill.background(); b.shadow.inherit=False
    if name: b.name=name
    if shape==MSO_SHAPE.ROUNDED_RECTANGLE: b.adjustments[0]=0.08
    tf=b.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
    for k in ('margin_left','margin_right'): setattr(tf,k,Inches(0.15))
    for j,(t,bold,size,color,after) in enumerate(paras):
        pa=tf.paragraphs[0] if j==0 else tf.add_paragraph(); pa.alignment=align; pa.space_after=Pt(after)
        r=pa.add_run(); r.text=t; r.font.name='Arial'; r.font.bold=bold; r.font.size=Pt(size); r.font.color.rgb=color
    return b
box(3.55,1.65,9.0,0.6,[("Emprender en Colombia es difícil",True,26,NAVY,0)],None,align=PP_ALIGN.LEFT,name='Titular slide 3')
cards=[("1 de 3","microempresas llega a los 5 años","Confecámaras"),
       ("85 %","de los trabajadores de microempresas son informales","DANE"),
       ("534.444","accidentes de trabajo en Colombia en 2025","Consejo Colombiano de Seguridad, con datos de Fasecolda")]
x0,w,gap=2.95,3.1,0.22
for k,(n,l,src) in enumerate(cards):
    b=box(x0+k*(w+gap),2.5,w,2.75,[(n,True,48,MAGENTA,6),(l,True,17,NAVY,8),(src,False,10,MUTED,0)],LIGHT,anchor=MSO_ANCHOR.TOP,name=f'Cifra {k+1}')
    b.text_frame.margin_top=Inches(0.3)
box(x0,5.5,3*w+2*gap,0.95,[("ODS 8 · Trabajo decente y crecimiento económico",True,20,WHITE,2),("Metas 8.3 y 8.8: empresas que se formalizan y crecen, con trabajo seguro",False,15,WHITE,0)],NAVY,name='Franja ODS')
p.save(f)
