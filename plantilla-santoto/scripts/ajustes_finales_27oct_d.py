# 27/10: sin precio en el pitch y uso del premio solo por categorías.
import sys
sys.path.insert(0,sys.argv[1]); from textos_final import NOTES,DEMO
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
NAVY=RGBColor(0,0x20,0x60); MAGENTA=RGBColor(0xB0,0x1E,0xC8)
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); S=p.slides
def sh(i,key): return [x for x in S[i-1].shapes if x.shape_id==key or x.name==key][0]
def runs(i,key,pi,texts,size=None,color=None):
    pa=sh(i,key).text_frame.paragraphs[pi]; assert len(pa.runs)==len(texts),(i,key,pi,[r.text for r in pa.runs])
    for r,t in zip(pa.runs,texts):
        r.text=t
        if size: r.font.size=Pt(size)
        if color: r.font.color.rgb=color
# Slide 5: sin precio
runs(5,29,0,["Validación: ","datos oficiales del DANE analizados en nuestra datatón."])
runs(5,33,1,["TAM · Colombia: más de 2 millones de negocios × suscripción anual estimada (DANE, Censo Económico)"])
runs(5,34,1,["SAM · Bogotá: 195.755 negocios analizados en nuestra datatón × suscripción anual estimada"])
runs(5,35,1,["SOM · meta a 2 años: 400 empresas en Bogotá (0,2 %)"])
# Slide 6: categorías sin cifras
runs(6,'Titulo premio',0,["En qué invertiremos el premio"])
cats=[("WhatsApp oficial","Un número verificado para hablar con los trabajadores"),
      ("Datos protegidos","IA de pago que no usa los datos de los trabajadores"),
      ("Plataforma para los pilotos","Base de datos segura, con copias de respaldo")]
for k,(a,b) in enumerate(cats):
    runs(6,f'Premio {k+1}',0,[a],size=20,color=MAGENTA)
    runs(6,f'Premio {k+1}',1,[b],size=13,color=NAVY)
for i,v in NOTES.items():
    S[i-1].notes_slide.notes_text_frame.text = v + ('\n\nDEMO (después de esta slide) · '+DEMO if i==6 else '')
p.save(f)
