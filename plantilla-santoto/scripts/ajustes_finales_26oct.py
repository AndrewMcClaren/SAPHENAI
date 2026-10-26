import sys,copy
sys.path.insert(0,sys.argv[1]); from textos import NOTES
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
NAVY=RGBColor(0,0x20,0x60); MAGENTA=RGBColor(0xB0,0x1E,0xC8); WHITE=RGBColor(255,255,255); LIGHT=RGBColor(0xEE,0xF0,0xFB)
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); S=p.slides
def sh(i,sid): return [x for x in S[i-1].shapes if x.shape_id==sid][0]
def runs(i,sid,pi,texts):
    pa=sh(i,sid).text_frame.paragraphs[pi]; assert len(pa.runs)==len(texts),(i,sid,pi,len(pa.runs))
    for r,t in zip(pa.runs,texts): r.text=t
def box(slide,x,y,w,h,lines,fill,color,shape=MSO_SHAPE.ROUNDED_RECTANGLE,name=None):
    b=slide.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h))
    if fill is None: b.fill.background()
    else: b.fill.solid(); b.fill.fore_color.rgb=fill
    b.line.fill.background(); b.shadow.inherit=False
    if name: b.name=name
    tf=b.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    for k in ('margin_left','margin_right','margin_top','margin_bottom'): setattr(tf,k,Inches(0.06))
    for j,(t,bold,size) in enumerate(lines):
        pa=tf.paragraphs[0] if j==0 else tf.add_paragraph(); pa.alignment=PP_ALIGN.CENTER
        r=pa.add_run(); r.font.name='Arial'; r.text=t; r.font.bold=bold; r.font.size=Pt(size); r.font.color.rgb=color
    return b
# Slide 1
runs(1,5,0,['Andres Felipe Parada Orozco · Fundador · Ingeniería de Datos'])
# Slide 2
t=sh(2,6).text_frame
runs(2,6,1,["SAPHEN ayuda con IA a las empresas pequeñas a cumplir las normas, empezando por la seguridad laboral: les pide las pruebas a los trabajadores por WhatsApp, las guarda con fecha y deja la carpeta lista."])
runs(2,6,2,["Para quién: ","el consultor de seguridad laboral y, después, el emprendedor que crea su empresa."])
runs(2,6,3,["Enfoque: ","la IA ayuda al consultor; no reemplaza a nadie."])
s2=S[1]
steps=[("Trabajador","manda la foto por WhatsApp"),("SAPHEN","la guarda con fecha"),("Consultor","tiene la carpeta lista")]
x0,y0,w,h,gap=2.45,5.55,2.35,0.95,0.45
for k,(a,b) in enumerate(steps):
    box(s2,x0+k*(w+gap),y0,w,h,[(a,True,15),(b,False,12)],NAVY if k!=1 else MAGENTA,WHITE,name=f'Flujo {k+1}')
    if k<2: box(s2,x0+k*(w+gap)+w+0.07,y0+0.33,gap-0.14,0.34,[],RGBColor(0x9A,0xA3,0xC8),WHITE,shape=MSO_SHAPE.RIGHT_ARROW,name=f'Flecha {k+1}')
# Slide 6
runs(6,17,0,["Seguir de la mano de la universidad"])
runs(6,19,0,["Premio: 3 pilotos con WhatsApp oficial e IA que protege los datos"])
s6=S[5]
box(s6,7.2,2.15,5.1,0.6,[("Qué haremos con los $900.000",True,18)],None,WHITE,name='Titulo premio')
for k,(m,l) in enumerate([("$210.000","WhatsApp oficial e IA que protege los datos de los trabajadores"),("$495.000","Plataforma y base de datos con copias de seguridad por 3 meses"),("$195.000","Dominio propio y reserva para imprevistos")]):
    b=box(s6,7.2,2.85+k*1.12,5.1,0.98,[(m,True,22),(l,False,12)],LIGHT,NAVY,name=f'Premio {k+1}')
    b.text_frame.paragraphs[0].runs[0].font.color.rgb=MAGENTA
for i,v in NOTES.items(): S[i-1].notes_slide.notes_text_frame.text=v
p.save(f)
