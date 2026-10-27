import sys
sys.path.insert(0,sys.argv[1]); from textos_27oct_final import NOTES,DEMO
from pptx import Presentation
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); S=p.slides
def sh(i,sid): return [x for x in S[i-1].shapes if x.shape_id==sid][0]
def runs(i,sid,pi,texts):
    pa=sh(i,sid).text_frame.paragraphs[pi]; assert len(pa.runs)==len(texts),(i,sid,pi,[r.text for r in pa.runs])
    for r,t in zip(pa.runs,texts): r.text=t
runs(1,4,1,["TU ASISTENTE PARA TENER TU EMPRESA EN REGLA DESDE EL PRIMER DÍA"])
runs(2,6,0,["Tu asistente para estar en regla desde el primer día"])
runs(2,6,1,["SAPHEN acompaña a tu empresa por WhatsApp, empezando por la seguridad de los trabajadores: pide las pruebas, las guarda con fecha y deja la carpeta lista."])
runs(2,6,2,["Para quién: ","empresas de todos los tamaños y quien acaba de crear la suya."])
runs(2,6,3,["Enfoque: ","acompaña a las personas; no reemplaza a nadie."])
runs(3,28,0,["1 de cada 3 microempresas llega a los 5 años (Confecámaras)"])
runs(3,29,2,["Emprender en Colombia es difícil: SAPHEN acompaña para que más empresas crezcan en regla."])
runs(4,14,0,["El problema. ","Hoy las pruebas de que una empresa cumple (fotos, firmas, capacitaciones) se pierden entre chats."])
runs(4,20,0,["Construido con asesores, profesores, mentores y el coordinador de emprendimiento."])
runs(5,10,0,["La empresa es nuestro cliente: ","paga una suscripción mensual. Empezamos por Bogotá, con los datos de nuestra datatón."])
runs(5,26,0,["Cómo llegamos: ","asesores de seguridad que ya acompañan empresas, y la universidad."])
runs(5,28,0,["Para quién: ","empresas de todos los tamaños y quien acaba de crear la suya."])
runs(6,17,0,["Programa social: estudiantes en práctica que acompañan a vendedores informales"])
for i,v in NOTES.items():
    S[i-1].notes_slide.notes_text_frame.text = v + ('\n\nDEMO (después de esta slide) · '+DEMO if i==6 else '')
p.save(f)
p=Presentation(f); S=p.slides
runs(4,15,0,["Propuesta de valor. ","SAPHEN pide las pruebas por WhatsApp, las guarda con fecha y deja la carpeta lista."])
runs(6,17,0,["Programa social: estudiantes en práctica con vendedores informales"])
p.save(f)
