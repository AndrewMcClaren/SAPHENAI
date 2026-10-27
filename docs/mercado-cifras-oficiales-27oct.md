# Mercado de SAPHEN con cifras oficiales — 27 de octubre de 2026

**Para qué:** reemplazar las cifras aproximadas del TAM, SAM y SOM por conteos de fuentes oficiales o gremiales, y corregir un dato del pitch.
**Precio interno para el cálculo (no se dice en el pitch):** $420.000 al año por empresa ($35.000 al mes).

## Lo que encontré

| Dato | Cifra | Fuente | Qué tan sólida |
|---|---|---|---|
| Unidades económicas urbanas en Colombia | **2.005.613** | DANE, Censo Económico Nacional Urbano 2024 (resultados preliminares) | Oficial. Incluye negocios sin trabajadores y sin registro |
| Unidades económicas en Bogotá | **359.991** (Visor CENU, consultado el 27/10/2026); 360.565 en el comunicado preliminar | DANE, Visor del Censo Económico Nacional Urbano | Oficial. **Usar 359.991**, que es la cifra del visor actual |
| Sectores en Bogotá | Comercio 55,1 % · Servicios 33,4 % · el resto industria, transporte, construcción y otros | DANE, Visor CENU (27/10/2026) | Oficial |
| Unidades de Bogotá con información económica 2023 | **195.755** | DANE, CENU, módulo de referencia sectorial 2023 (API usada en la datatón) | Oficial. **Es un subconjunto**, no el total de Bogotá |
| Empresas activas (formales) en Colombia, cierre 2025 | **1.805.564** | Confecámaras con datos del RUES (vía prensa) | Gremial/oficial; verificar en el informe de Confecámaras |
| Empresas afiliadas a riesgos laborales (ARL), cierre 2025 | **1.310.396** (1,28 millones en el primer trimestre) | Fasecolda (vía documento técnico de estadísticas del SGRL y ACHC) | Gremial; **es la cifra más cercana a "empresas obligadas a tener SG-SST"**, porque son las que tienen trabajadores afiliados |
| Trabajadores afiliados a ARL, 2025 | **12,83 millones** | Fasecolda (vía ACHC) | Gremial |
| Empresas activas en Bogotá, 2025 | **432.275** (493.825 en toda la jurisdicción de la CCB) | Cámara de Comercio de Bogotá | Oficial (registro mercantil) |
| Tamaño de las empresas de Bogotá | 92,4 % micro · 5,3 % pequeñas · 1,5 % medianas · 0,8 % grandes | Observatorio de Desarrollo Económico de Bogotá con datos de la CCB (sept. 2025) | Oficial (distrital) |
| Empresas creadas en Colombia | **297.475** en 2024; 173.907 en el primer semestre de 2025 | Confecámaras, Dinámica de creación de empresas | Gremial/oficial |
| Empresas creadas en Bogotá, 2025 | **83.158** | Cámara de Comercio de Bogotá | Oficial |
| Supervivencia a 5 años | 33,5 % (microempresas 33,4 %); sociedades 44 %, personas naturales 30 % | Confecámaras | Gremial/oficial |

## Corrección importante para el pitch

Hoy el guion dice "Empezamos por **los 195.755 negocios de Bogotá**". Bogotá tiene **359.991** unidades según el visor del CENU; las 195.755 son las que tienen información económica en el módulo que se analizó en la datatón. Hay que decir "**analizamos 195.755 negocios de Bogotá**" (sin "los"), o usar el total.

## Propuesta de TAM, SAM y SOM con estas cifras

| | Base | Cálculo | Valor al año |
|---|---|---|---|
| **TAM** | Empresas afiliadas a ARL en Colombia, es decir, con trabajadores y obligadas a tener SG-SST (Fasecolda, 2025) | 1.310.396 × $420.000 | **~$550.000 millones** |
| **SAM** | Empresas activas en Bogotá (CCB, 2025) | 432.275 × $420.000 | **~$181.500 millones** |
| **SOM** | Meta a 2 años: 400 empresas en Bogotá (0,09 % del SAM) | 400 × $420.000 | **~$168 millones** |

**Por qué este TAM es mejor que el anterior ($840.000 M con 2 millones de negocios):** el CENU cuenta negocios sin trabajadores, puestos en la calle y unidades sin registro, que no están obligados a tener SG-SST ni pueden pagar. Las empresas afiliadas a ARL son, por definición, las que tienen trabajadores y deben cumplir. El TAM baja, pero es defendible.

**Alternativas si el jurado pregunta:**
- TAM con el RUES (empresas formales activas): 1.805.564 × $420.000 = ~$758.000 millones.
- SAM solo con pequeñas y medianas de Bogotá (6,8 %, unas 29.400 empresas, las que más pueden pagar): ~$12.300 millones.

## Fuentes

- DANE, CENU 2024 (preliminares): [La República](https://www.larepublica.co/economia/en-colombia-son-mas-de-2-millones-unidades-economicas-que-hay-en-zonas-urbanas-4267576), [El Tiempo](https://www.eltiempo.com/economia/sectores/radiografia-de-la-economia-urbana-de-colombia-hay-mas-de-2-millones-de-negocios-y-mas-de-210-000-de-ellos-se-realizan-en-la-calle-3507775), [Valora Analitik](https://www.valoraanalitik.com/censo-economico-del-dane-identifico-mas-de-dos-millones-de-empresas-y-negocios-en-colombia/)
- Fasecolda, afiliación a riesgos laborales: [ACHC, Siniestralidad laboral en Colombia 2025](https://revistahospitalaria.org/cifras-del-pais/siniestralidad-laboral-en-colombia-2025/), [Estadísticas del SGRL 2025](https://murciayarenas.com/wp-content/uploads/2026/04/ESTADISTICAS-ATEL-2025.pdf), [OISS, Perfil de la SST Colombia 2025](https://oiss.org/wp-content/uploads/2025/05/Perfil-de-la-STT_Digital.pdf)
- Confecámaras y RUES: [Dinámica de creación de empresas 2024](https://confecamaras.org.co/en-2024-se-crearon-en-el-pais-297-475-empresas-senala-informe-de-confecamaras/), [Primer semestre 2025](https://confecamaras.org.co/wp-content/uploads/2025/08/dinamica-de-creacion-de-empresas-en-colombia-op2-web.pdf), [1.805.564 empresas activas en 2025](https://notitoro.com/colombia-aumento-empresas-activas/)
- Cámara de Comercio de Bogotá y Observatorio de Desarrollo Económico: [Comunicado CCB 2026](https://www.ccb.org.co/es/de-interes/comunicados/la-camara-de-comercio-de-bogota-impactara-a-230000-empresarios-y-generara-mas-de-590000-oportunidades-comerciales-durante-2026), [Boletín Dinámica empresarial No. 52](https://observatorio.desarrolloeconomico.gov.co/wp-content/uploads/2025/10/Bol-DinEmpre-N-052-20251021-v2.pdf), [Empresas activas por tamaño (CCB)](https://www.ccb.org.co/es/informacion-especializada/observatorio/dinamica-empresarial/empresas-activas/tamano)

**Pendiente de verificar en la fuente original:** la cifra de 1.310.396 empresas afiliadas a ARL (viene de un documento que cita a Fasecolda) y la de 1.805.564 empresas activas (viene de prensa que cita a Confecámaras).
