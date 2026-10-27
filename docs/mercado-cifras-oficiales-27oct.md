# Mercado de SAPHEN con cifras oficiales — 27 de octubre de 2026 (verificado)

**Para qué:** que cada cifra del pitch tenga fuente original, año o corte, y la definición correcta.
**Cómo se verificó:** el 27/10 el agente `verificador-cifras` buscó cada número en la fuente original (DANE, Confecámaras, Fasecolda, Consejo Colombiano de Seguridad, Cámara de Comercio de Bogotá, Observatorio de Desarrollo Económico). Desde este entorno no se pudieron abrir los PDF (la red bloquea esos dominios), así que se confirmó con el texto que indexa el buscador. Cuando una cifra solo aparece en prensa o en un tercero, se dice.
**Precio interno para el cálculo (no se dice en el pitch):** $420.000 al año por empresa ($35.000 al mes).

## Cifras del pitch

| Cómo se dice | Valor verificado y corte | Fuente original | Confianza |
|---|---|---|---|
| "1 de cada 3 microempresas llega a los 5 años" (slide 3) | **32 %** de las microempresas; 32,1 % del total: de 306.607 empresas creadas en 2019, 98.383 seguían activas en 2024. El estudio anterior (2017 → 2022) daba 33,4 % en microempresas | [Confecámaras con BID Invest, octubre de 2025](https://confecamaras.org.co/wp-content/uploads/2025/10/movilidad-empresarial-pdf-completo-23.pdf) · [El Heraldo, 03/10/2025](https://www.elheraldo.co/economia/2025/10/03/de-las-mas-de-306-mil-empresas-creadas-en-2019-solo-el-32-sigue-activa-cinco-anos-despues/) | Gremial (datos del RUES) |
| "85 % de los trabajadores de microempresas son informales" (slide 3) | **85,1 %** en empresas de hasta 10 personas, trimestre junio-agosto de 2026 (publicado el 13/10/2026). Total nacional: 54,8 %. Es un porcentaje de **personas**, no de empresas | [DANE, boletín de ocupación informal, junio-agosto de 2026](https://www.dane.gov.co/files/operaciones/GEIH/bol-GEIHEISS-jun-ago2026.pdf) | Oficial |
| "534.444 accidentes de trabajo en Colombia en 2025" (slide 3) | 534.444 accidentes, 10.294 enfermedades calificadas y 438 muertes en 2025. Solo cuenta a los 13,5 millones de trabajadores afiliados. No decir "calificados" ni "con datos de Fasecolda" | [Consejo Colombiano de Seguridad, informe 2025](https://ccs.org.co/observatorio/assets/boletin_fasecolda/6997727873dbe.pdf) · [nota del CCS](https://ccs.org.co/siniestralidad-laboral-2025-ccs/) | Gremial |
| TAM: "más de 1,2 millones de empresas con trabajadores afiliados a riesgos laborales" (slide 5) | **1.234.903 empresas** y 13.182.456 trabajadores, con corte a mitad de 2025 | [Fasecolda, comunicado del 24/09/2025](https://www.fasecolda.com/wp-content/uploads/COMUNICADO-CONVENCION_vf24092025-1.pdf) | Gremial |
| SAM: "432.275 empresas activas en Bogotá" (slide 5) | 432.275 en Bogotá y 493.825 en toda la jurisdicción de la CCB, año 2025 (+2 %). Incluye personas naturales sin trabajadores | [Cámara de Comercio de Bogotá, empresas activas](https://www.ccb.org.co/es/informacion-especializada/observatorio/dinamica-empresarial/empresas-activas) | Oficial (registro mercantil) |
| "En la datatón analizamos 195.755 negocios de Bogotá" (slide 5) | Son los negocios con información económica de 2023 en el módulo del CENU que usó la datatón, **no el total**. Bogotá tiene 359.991 unidades en el visor del CENU | DANE, CENU (API y visor) | Oficial |

## Mercado (slide 5)

| | Base | Cálculo | Valor al año | En la slide |
|---|---|---|---|---|
| **TAM** | Empresas afiliadas a riesgos laborales en Colombia (Fasecolda, mitad de 2025) | 1.234.903 × $420.000 | $518.659 millones | **$518.700 M**; en voz alta, "más de 500.000 millones" |
| **SAM** | Empresas activas en Bogotá (CCB, 2025) | 432.275 × $420.000 | $181.556 millones | **$181.600 M**; en voz alta, "más de 180.000 millones" |
| **SOM** | Meta a 2 años | 400 × $420.000 | $168 millones | **$168 M** · menos del 0,1 % del SAM |

**Por qué esta base del TAM es defendible:** todo trabajador dependiente debe estar afiliado a riesgos laborales (Ley 1562 de 2012) y el SG-SST aplica a todo empleador (Decreto 1072 de 2015 y Resolución 0312 de 2019). Las empresas afiliadas son, entonces, las que están obligadas a cumplir.

**Límites que hay que conocer:**
- Es un piso: no cuenta a los empleadores informales que no afilian a sus trabajadores.
- Incluye entidades públicas y empresas grandes que ya tienen su propio equipo de seguridad laboral.
- El SAM de la CCB cuenta todas las empresas registradas en Bogotá, tengan o no trabajadores, así que no es un subconjunto exacto del TAM. Se presenta como **techo** de Bogotá. Para afinarlo habría que sacar de MinSalud las empresas afiliadas a riesgos laborales en Bogotá.

## Otras cifras verificadas (para preguntas)

| Dato | Valor y corte | Fuente | Confianza |
|---|---|---|---|
| Unidades económicas urbanas en Colombia | 2.005.613 (preliminar, 11/11/2025; la tercera entrega de mayo de 2026 mantiene la cifra). Incluye ventas en la calle y negocios sin trabajadores | [DANE, CENU](https://www.dane.gov.co/index.php/actualidad-dane/5878-el-dane-presento-los-resultados-preliminares-del-censo-economico-nacional-urbano) | Oficial |
| Unidades económicas en Bogotá | 359.991 (visor del CENU, 27/10/2026). Comercio 55,1 %, servicios 33,4 % | DANE, visor del CENU | Oficial |
| Trabajadores afiliados a riesgos laborales | 13.510.827 en 2025 (12,83 millones era el primer trimestre) | Consejo Colombiano de Seguridad, informe 2025 | Gremial |
| Empresas creadas en Colombia | 297.475 en 2024; 173.907 en el primer semestre de 2025 | [Confecámaras](https://confecamaras.org.co/en-2024-se-crearon-en-el-pais-297-475-empresas-senala-informe-de-confecamaras/) | Gremial |
| Empresas creadas en Bogotá | 83.158 en 2025 (+6,2 %) | Cámara de Comercio de Bogotá | Oficial |
| Tamaño de las empresas de Bogotá | 92,4 % micro, 5,3 % pequeñas, 1,5 % medianas, 0,8 % grandes, **sobre 406.513 matrículas activas y vigentes a septiembre de 2025** (no sobre las 432.275 de la CCB) | [Observatorio de Desarrollo Económico, Boletín 52](https://observatorio.desarrolloeconomico.gov.co/wp-content/uploads/2025/10/Bol-DinEmpre-N-052-20251021-v2.pdf) | Oficial (Distrito) |
| Empresas activas en Colombia | 1.739.405 al cierre de 2024. La cifra de 1.805.564 para 2025 solo aparece en prensa | Confecámaras / RUES | Gremial (2024); prensa (2025) |

## Cifras que NO se dicen

- "1.310.396 empresas afiliadas": no tiene fuente primaria (solo aparece en un PDF de un despacho de abogados).
- "12,83 millones de trabajadores afiliados en 2025": es del primer trimestre.
- "Los 195.755 negocios de Bogotá", como si fueran todos.
- "534.444 accidentes **calificados**" o "con datos de Fasecolda".
- "El 85 % de las **microempresas** son informales": el porcentaje es de personas.
- "El 92,4 % de las 432.275 empresas de Bogotá son micro": esa distribución es de otro universo y otro corte.
- "1.805.564 empresas activas" con siete dígitos.
- "Estar en regla hace que la empresa sobreviva": el estudio de Confecámaras no mide esa causa.
