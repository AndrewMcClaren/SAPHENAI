# 27/10: versión "muy directa y sin tecnicismos" después de la prueba con un amigo.
# La idea principal se dice en la primera frase y se repite en la portada y en la slide 2.
import sys
sys.path.insert(0,sys.argv[1]); from textos_claro import NOTES,DEMO
from pptx import Presentation
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); S=p.slides
def sh(i,key): return [x for x in S[i-1].shapes if x.shape_id==key or x.name==key][0]
def runs(i,key,pi,texts):
    pa=sh(i,key).text_frame.paragraphs[pi]; assert len(pa.runs)==len(texts),(i,key,pi,[r.text for r in pa.runs])
    for r,t in zip(pa.runs,texts): r.text=t
runs(1,4,1,["TU ASISTENTE POR WHATSAPP PARA CUMPLIR LA LEY, SIN PAPELEO"])
runs(2,6,0,["Un asistente por WhatsApp que ayuda a tu empresa a cumplir la ley"])
runs(2,6,1,["Ejemplo: la ley obliga a demostrar que los trabajadores se capacitan. SAPHEN se lo pide a cada uno por WhatsApp y guarda la prueba con fecha."])
runs(5,33,1,["TAM · Todo el país: 1.234.903 empresas con trabajadores afiliados a riesgos laborales (Fasecolda, 2025) × lo que pagaría cada una al año (estimado)"])
runs(5,34,1,["SAM · Bogotá: 432.275 empresas activas (Cámara de Comercio de Bogotá, 2025) × lo que pagaría cada una al año (estimado)"])
for i,v in NOTES.items():
    S[i-1].notes_slide.notes_text_frame.text = v + ('\n\nDEMO (después de esta slide) · '+DEMO if i==6 else '')
p.save(f)
