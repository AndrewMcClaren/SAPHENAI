# 27/10: mercado con cifras oficiales (SAM de la Cámara de Comercio de Bogotá), sin enlaces repetidos
# ni el de YouTube, y el flujo de la slide 2 explicado sin la palabra "carpeta".
import sys
sys.path.insert(0,sys.argv[1]); from textos_final import NOTES,DEMO
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
NAVY=RGBColor(0,0x20,0x60); MAGENTA=RGBColor(0xB0,0x1E,0xC8); WHITE=RGBColor(255,255,255); GRIS=RGBColor(0x9A,0xA3,0xC8)
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); S=p.slides
def sh(i,key): return [x for x in S[i-1].shapes if x.shape_id==key or x.name==key][0]
def quitar(i,key): x=sh(i,key); x._element.getparent().remove(x._element)
def runs(i,key,pi,texts,size=None):
    pa=sh(i,key).text_frame.paragraphs[pi]; assert len(pa.runs)==len(texts),(i,key,pi,[r.text for r in pa.runs])
    for r,t in zip(pa.runs,texts):
        r.text=t
        if size: r.font.size=Pt(size)

# Slide 2: sin enlace de YouTube, texto sin "carpeta" y flujo nuevo
quitar(2,2)
runs(2,6,2,["Para quién: ","empresas de todos los tamaños y emprendedores nuevos."])
runs(2,6,1,["SAPHEN acompaña a tu empresa por WhatsApp, empezando por la seguridad de los trabajadores: recuerda lo que hay que hacer, recoge las pruebas de que se cumplió y las guarda con fecha."])
for n in ('Flujo 1','Flujo 2','Flujo 3','Flecha 1','Flecha 2'): quitar(2,n)
s2=S[1]
def tarjeta(x,y,w,h,titulo,detalle,fill,name):
    b=s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h)); b.name=name
    b.fill.solid(); b.fill.fore_color.rgb=fill; b.line.fill.background(); b.shadow.inherit=False; b.adjustments[0]=0.12
    tf=b.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    for k in ('margin_left','margin_right'): setattr(tf,k,Inches(0.12))
    for j,(t,bold,size) in enumerate([(titulo,True,15),(detalle,False,12)]):
        pa=tf.paragraphs[0] if j==0 else tf.add_paragraph(); pa.alignment=PP_ALIGN.CENTER; pa.space_after=Pt(3)
        r=pa.add_run(); r.text=t; r.font.name='Arial'; r.font.bold=bold; r.font.size=Pt(size); r.font.color.rgb=WHITE
pasos=[("1. SAPHEN escribe","\u201cJuan, envía la foto de la capacitación de hoy\u201d",NAVY),
       ("2. Juan responde","Manda la foto por el mismo WhatsApp",NAVY),
       ("3. Queda guardado","Con fecha, listo para una inspección del Ministerio del Trabajo",MAGENTA)]
x0,y0,w,h,gap=2.37,5.2,2.35,1.35,0.3
for k,(t,d,c) in enumerate(pasos):
    tarjeta(x0+k*(w+gap),y0,w,h,t,d,c,f'Paso {k+1}')
    if k<2:
        a=s2.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW,Inches(x0+k*(w+gap)+w+0.05),Inches(y0+h/2-0.15),Inches(gap-0.1),Inches(0.3)); a.name=f'Flecha paso {k+1}'
        a.fill.solid(); a.fill.fore_color.rgb=GRIS; a.line.fill.background()

# Slide 4: sin el enlace repetido y sin "carpeta"
quitar(4,34)
runs(4,'Etapa 1',2,["Avisos, pruebas por WhatsApp y todo en orden para una inspección"])

# Slide 5: mercado con cifras oficiales
runs(5,33,0,["$550.000 M"],size=36); runs(5,33,1,["TAM · Colombia: 1.310.396 empresas con trabajadores afiliados a una ARL (Fasecolda, 2025) × suscripción anual estimada"])
runs(5,34,0,["$181.600 M"],size=36); runs(5,34,1,["SAM · Bogotá: 432.275 empresas activas (Cámara de Comercio de Bogotá, 2025) × suscripción anual estimada"])
runs(5,35,0,["$168 M"],size=36); runs(5,35,1,["SOM · meta a 2 años: 400 empresas en Bogotá (0,09 % del SAM)"])
runs(5,29,0,["Validación: ","en la datatón analizamos 195.755 negocios de Bogotá con datos del DANE."])

for i,v in NOTES.items():
    S[i-1].notes_slide.notes_text_frame.text = v + ('\n\nDEMO (después de esta slide) · '+DEMO if i==6 else '')
p.save(f)
