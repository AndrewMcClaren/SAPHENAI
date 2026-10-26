import sys
sys.path.insert(0,sys.argv[1]); from textos import NOTES
from pptx import Presentation
f='pitch-santoto-emprende-2026-v2.pptx'; p=Presentation(f); S=p.slides
def sh(i,key):
    for x in S[i-1].shapes:
        if x.shape_id==key or x.name==key: return x
    raise KeyError((i,key))
def runs(i,key,pi,texts):
    pa=sh(i,key).text_frame.paragraphs[pi]; assert len(pa.runs)==len(texts),(i,key,pi,[r.text for r in pa.runs])
    for r,t in zip(pa.runs,texts): r.text=t
# Slide 2
runs(2,6,1,["SAPHEN ayuda a las empresas pequeñas a cumplir las normas por WhatsApp, empezando por la seguridad de sus trabajadores: pide las pruebas, las guarda con fecha y deja la carpeta lista."])
runs(2,6,2,["Para quién: ","las empresas pequeñas y quien acaba de crear la suya."])
runs(2,6,3,["Enfoque: ","ayuda a las personas; no reemplaza a nadie."])
runs(2,'Flujo 3',0,["Empresa"])
# Slide 3
runs(3,28,0,["8 de cada 10 negocios de Bogotá tienen menos de 6 personas (datos de nuestra datatón)"])
# Slide 4
runs(4,24,0,["Se programa la tarea: capacitación, examen o inspección"])
runs(4,15,0,["Propuesta de valor. ","Hoy las pruebas se pierden entre chats. SAPHEN las pide por WhatsApp y las guarda con fecha."])
runs(4,19,0,["Diferencial. ","Ninguno de 8 competidores junta WhatsApp, pruebas con fecha y carpeta para imprimir."])
# Slide 5
runs(5,10,0,["Llegamos por dos caminos: ","el asesor de seguridad que ya acompaña a las empresas pequeñas y el emprendedor que acaba de crear la suya."])
runs(5,26,0,["Hoy, asesores: ","una sola venta llega a todas las empresas que acompañan."])
runs(5,33,0,["195.755"]); runs(5,33,1,["negocios de Bogotá analizados en nuestra datatón (DANE, Censo Económico 2024)"])
# Slide 6
runs(6,15,0,["Empresas y asesores para el piloto"])
for i,v in NOTES.items(): S[i-1].notes_slide.notes_text_frame.text=v
p.save(f)
