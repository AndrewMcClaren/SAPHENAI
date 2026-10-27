import sys
sys.path.insert(0,sys.argv[1]); from textos_demo import NOTES,DEMO
from pptx import Presentation
from pptx.util import Pt
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); S=p.slides
def sh(i,sid): return [x for x in S[i-1].shapes if x.shape_id==sid][0]
def runs(i,sid,pi,texts,size=None):
    pa=sh(i,sid).text_frame.paragraphs[pi]; assert len(pa.runs)==len(texts),(i,sid,pi,[r.text for r in pa.runs])
    for r,t in zip(pa.runs,texts):
        r.text=t
        if size: r.font.size=Pt(size)
# Quitar "Etapa de Ideación"
runs(1,4,1,["CUMPLIR LAS NORMAS, SIN PAPELEO"])
x=sh(2,5); x._element.getparent().remove(x._element)
runs(5,9,1,["(MERCADO OBJETIVO Y CÓMO LLEGAMOS)"])
# TAM, SAM, SOM en la columna derecha de la slide 5
runs(5,33,0,["$840.000 M"],size=36); runs(5,33,1,["TAM · Colombia: más de 2 millones de negocios × $420.000 al año (DANE, Censo Económico)"])
runs(5,34,0,["$82.200 M"],size=36); runs(5,34,1,["SAM · Bogotá: 195.755 negocios analizados en nuestra datatón × $420.000 al año"])
runs(5,35,0,["$168 M"],size=36); runs(5,35,1,["SOM · meta a 2 años: 400 empresas en Bogotá (0,2 %) × $420.000 al año"])
runs(5,29,0,["Precio: ","$35.000 por empresa al mes (la competencia, ~$158.000)."])
for i,v in NOTES.items():
    S[i-1].notes_slide.notes_text_frame.text = v + ('\n\nDEMO (después de esta slide) · '+DEMO if i==6 else '')
p.save(f)
