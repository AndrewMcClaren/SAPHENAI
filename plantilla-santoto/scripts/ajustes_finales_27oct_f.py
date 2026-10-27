# 27/10: correcciones del verificador de cifras (fuentes de la slide 3, TAM con el dato publicado por Fasecolda,
# SOM "menos del 0,1 %", "pagará" en vez de "paga") y notas al día.
import sys
sys.path.insert(0,sys.argv[1]); from textos_final import NOTES,DEMO
from pptx import Presentation
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); S=p.slides
def sh(i,key): return [x for x in S[i-1].shapes if x.shape_id==key or x.name==key][0]
def runs(i,key,pi,texts):
    pa=sh(i,key).text_frame.paragraphs[pi]; assert len(pa.runs)==len(texts),(i,key,pi,[r.text for r in pa.runs])
    for r,t in zip(pa.runs,texts): r.text=t
runs(3,'Cifra 1',2,["Confecámaras, 2025"])
runs(3,'Cifra 2',2,["DANE, junio-agosto de 2026"])
runs(3,'Cifra 3',2,["Consejo Colombiano de Seguridad, 2025"])
runs(5,10,0,["La empresa es nuestro cliente: ","pagará una suscripción mensual. Empezamos por Bogotá, la ciudad que analizamos en la datatón."])
runs(5,33,0,["$518.700 M"])
runs(5,33,1,["TAM · Colombia: 1.234.903 empresas con trabajadores afiliados a riesgos laborales (Fasecolda, 2025) × suscripción anual estimada"])
runs(5,35,1,["SOM · meta a 2 años: 400 empresas en Bogotá (menos del 0,1 % del SAM)"])
for i,v in NOTES.items():
    S[i-1].notes_slide.notes_text_frame.text = v + ('\n\nDEMO (después de esta slide) · '+DEMO if i==6 else '')
p.save(f)
