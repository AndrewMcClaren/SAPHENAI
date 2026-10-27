# Ajuste del 27/10: slide 4 (qué hace la tecnología), slide 6 (negocio de largo plazo con impacto social) y notas.
import sys
sys.path.insert(0,sys.argv[1]); from textos_final import NOTES,DEMO
from pptx import Presentation
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); S=p.slides
def sh(i,sid): return [x for x in S[i-1].shapes if x.shape_id==sid][0]
def runs(i,sid,pi,texts):
    pa=sh(i,sid).text_frame.paragraphs[pi]; assert len(pa.runs)==len(texts),(i,sid,pi,[r.text for r in pa.runs])
    for r,t in zip(pa.runs,texts): r.text=t
runs(4,15,0,["Propuesta de valor. ","SAPHEN avisa antes de cada vencimiento, recibe documentos y fotos por WhatsApp y arma la carpeta de cada empresa."])
runs(6,17,0,["Crecer con la universidad: negocio de largo plazo con impacto social"])
for i,v in NOTES.items():
    S[i-1].notes_slide.notes_text_frame.text = v + ('\n\nDEMO (después de esta slide) · '+DEMO if i==6 else '')
p.save(f)
