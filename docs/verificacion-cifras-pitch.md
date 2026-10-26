# Verificación de cifras del pitch (Santoto Emprende, 27 oct 2026)

**Para qué sirve:** cada dato de las 4 slides con su estado, su fuente y qué responder si el jurado pregunta. Revisado el 17/10/2026.

**Estados:**
- **Verificado:** tiene fuente pública citada en `docs/informe-saphen.md` o encontrada en esta revisión.
- **Cálculo:** sale de otros datos de esta tabla.
- **Supuesto:** hipótesis del modelo, pendiente de validar en las entrevistas Mom Test.
- **Dato tuyo:** solo lo puedes respaldar tú; ten la evidencia a mano.

## Correcciones aplicadas el 17/10

| Antes | Problema | Ahora |
|---|---|---|
| "El 58% no cumple" | El estudio no mide el porcentaje de empresas que incumplen: mide que 28 empresas cumplían en promedio el 42% de los estándares. 100 − 42 no da "58% de empresas". | "Las empresas cumplen en promedio solo el 42% de los estándares" |
| "1,7 millones de empresas están obligadas" | Son empresas registradas; no todas tienen trabajadores. | "Hay 1,7 millones de empresas y toda empresa con al menos un trabajador debe tener SG-SST" |
| "60% de su tiempo en papeleo" | Sin fuente. | Se quitó el porcentaje |
| "$300.000/mes por cliente" | Solo era el extremo bajo del rango. | "$250.000 a $680.000 al mes" (rango publicado) |
| "Inspección → multas de hasta $42 millones" | $42M es el tope cuando el incumplimiento **causa un accidente mortal**, no el de una inspección (en una inspección el tope en microempresa es $8,75M). | "Si un incumplimiento termina en un accidente mortal: $42M (micro) y $262M (pequeña)" |
| Slide 2 "10-15 empresas" y slide 4 "15-30 empresas" | Se contradecían. | 10-15 en ambas |
| "~10.000 consultores" con la triangulación 1,5M × 42% ÷ 15 | Esa cuenta da 42.000, no 10.000, y usaba mal el 42%. | Anclado a las 171.571 licencias SST de MinSalud |
| "$84,000M", "$350,000" | En Colombia la coma es decimal: "$84,000M" se puede leer como 84 millones. | "$84.000 millones", "$350.000" |
| "LA SOLUCIÓN", "MERCADO, TRACCIÓN Y VISIÓN" | No usaban los nombres de los criterios del jurado. | "PROPUESTA DE VALOR" y "MERCADO, PROTOTIPO Y VISIÓN" |
| "318 tests pasando en producción" | El WhatsApp corre en el sandbox de Twilio. | "318 pruebas automatizadas pasando" |

## Slide 2 — El problema

| Dato | Estado | Fuente | Si el jurado pregunta |
|---|---|---|---|
| 1,7 millones de empresas | Verificado | Confecámaras/RUES: 1.739.405 empresas registradas al cierre de 2024 (informe de enero 2025) | "Son las registradas en cámaras de comercio; el 99,5% son mipymes." |
| Toda empresa con al menos un trabajador debe tener SG-SST | Verificado | Decreto 1072 de 2015 y Resolución 0312 de 2019 | "Aplica desde el primer trabajador. Una microempresa de riesgo I-III debe cumplir 7 estándares; una de 11 a 50, 21." |
| Cumplimiento promedio del 42% | Verificado, con matiz | García-Carreño, Navarro-Ardila y Parra-Osorio (2020), revista *Via Inveniendi Et Iudicandi* (U. Santo Tomás): 28 empresas | "Es una revisión académica con muestra pequeña. No existe una cifra oficial nacional; por eso usamos el dato académico." |
| El consultor maneja 10-15 empresas | **Supuesto** | Ninguna pública | Confírmalo con las 2 consultoras antes del 27. Si lo confirman: "Es lo que nos dijeron las consultoras con las que trabajamos." |
| El papeleo no le deja aceptar más clientes | **Supuesto** | Hipótesis del modelo | Igual que arriba: respáldalo con lo que te dijeron las consultoras. |
| $250.000 a $680.000 al mes por empresa | Verificado | Rango de mercado citado en el blog de Mentora Colombia ("cuánto cuesta el SG-SST"). No es el precio de Mentora: el suyo va de $349.000 a $1.490.000 + IVA según el tamaño | "Es el rango de mercado publicado para el mantenimiento mensual." |
| $42M (micro) y $262M (pequeña) por accidente mortal | Verificado | Decreto 472 de 2015, compilado en el Decreto 1072: 24 y 150 SMMLV; SMMLV 2026 = $1.750.905 (Decreto 1469 de 2025) | "Desde el Decreto 2642 de 2022 se calculan en UVT; las cifras en pesos son la equivalencia con el salario mínimo 2026." |
| Cierre del establecimiento | Verificado | Ley 1610 de 2013: 3-10 días hábiles, 10-30 si hay reincidencia | "Aplica cuando hay condiciones que ponen en peligro la vida de los trabajadores." |

## Slide 3 — Propuesta de valor

| Dato | Estado | Fuente | Si el jurado pregunta |
|---|---|---|---|
| Desde $35.000 por empresa al mes | Dato tuyo | Plan Starter: $350.000 ÷ 10 empresas | "Es el plan de entrada; en el plan Pro baja a $28.000 por empresa." |
| Retorno de 7 a 19 veces | Cálculo | $250.000 ÷ $35.000 ≈ 7; $680.000 ÷ $35.000 ≈ 19 | "Compara lo que el consultor cobra por empresa con lo que le cuesta SAPHEN por empresa." |
| De 15 a 40-50 empresas | **Supuesto (meta)** | Hipótesis del modelo | "Es la meta que vamos a medir en los pilotos." Está escrito como meta en la slide. |
| ODS 8, meta 8.8 | Verificado | Agenda 2030 (ONU): proteger los derechos laborales y promover entornos de trabajo seguros | "La meta 8.8 habla literalmente de entornos de trabajo seguros." |
| Las mipymes generan el 80% del empleo | Verificado (fuente secundaria) | Acopi y Anif, citados por La República (2023) | — |
| Coordinador SST de planta: más de $2,1M al mes | Verificado | Computrabajo: $2.143.980/mes en promedio para coordinador de salud ocupacional | "Solo salario, sin prestaciones." |

## Slide 4 — Mercado, prototipo y visión

| Dato | Estado | Fuente | Si el jurado pregunta |
|---|---|---|---|
| Más de 170.000 licencias SST | Verificado (fuente secundaria) | Safetya, con datos del módulo de consulta de MinSalud: 171.571 licencias entre 2013 y junio de 2022 | "Una persona puede tener varias licencias (técnico, luego profesional), así que el número de personas es menor." |
| ~10.000 consultores independientes | **Estimación propia** | Fracción conservadora (~6%) de las licencias | "No existe un registro de consultores independientes. Partimos de las licencias y tomamos una fracción conservadora; la vamos a afinar con ARL y gremios." |
| 50 consultores × 15 empresas = 750 | Cálculo | — | — |
| $84.000 millones al año | Cálculo | 10.000 × $700.000 (plan Pro) × 12 meses | "Es el mercado total si todos los consultores tomaran el plan Pro; no es una proyección de ventas." |
| Prototipo funcional | Verificable | saphenai.lovable.app; el WhatsApp corre sobre el sandbox de Twilio | "El prototipo valida los flujos; el capital semilla es para pasarlo a producción con número verificado." |
| 318 pruebas automatizadas | Dato tuyo | — | Ten una captura del reporte de pruebas. |
| 2 consultoras comprometieron pilotos | Dato tuyo, **débil** | Entrevista del 11/06 (`docs/entrevista-jennifer-notas.md`): Jennifer **ofreció proponerles un piloto gratuito a sus clientes**, pero no confirmó un piloto y no hay contacto desde el 17/06 | Si esta semana no consigues un sí por escrito de 2 consultoras, cambia la frase a: "1 consultora SST ofreció llevar un piloto gratuito a sus clientes". Es la pregunta más probable del jurado. |

## Las 6 preguntas más probables del jurado

1. **"¿Cómo saben que el consultor maneja 10-15 empresas?"** → Lo que te dijeron las 2 consultoras. Confírmalo con ellas esta semana.
2. **"¿Por qué el consultor pagaría si hoy usa Excel gratis?"** → Cada empresa extra le deja $250.000-$680.000 al mes; SAPHEN le cuesta $35.000 por empresa.
3. **"¿Qué los diferencia de Mentora?"** → Mentora vende a la pyme; SAPHEN le vende al consultor y multiplica su portafolio.
4. **"¿Qué pasa con los datos de los trabajadores?"** → Hoy el prototipo usa datos de demo; antes del primer piloto pasamos a IA de pago con protección de datos y autorización de los titulares (Ley 1581).
5. **"¿En qué usarían el capital semilla?"** → Número de WhatsApp verificado, IA de pago y los primeros pilotos.
6. **"¿De dónde sale el mercado de $84.000 millones?"** → Tabla de arriba: licencias, fracción conservadora, plan Pro × 12.

## Pendientes que no puedo verificar yo

- Nombre en la portada: dice "Andres", sin tilde. Si tu nombre lleva tilde, corrígelo.
- El video de 2 minutos en YouTube, enlazado en la slide 2, se grabó con el posicionamiento anterior ("4 agentes"). No se puede cambiar el que ya está inscrito, pero en el pitch en vivo manda el discurso nuevo.

## Norma nueva verificada (26/10/2026)

| Dato | Estado | Fuente | Cómo usarlo |
|---|---|---|---|
| Decreto 720 de 2026: los inspectores del Ministerio del Trabajo pueden ordenar 13 medidas preventivas inmediatas (entre ellas, suspender actividades y exigir medidas urgentes del SG-SST), que no son sanción y rigen desde la notificación | Verificado | Decreto 720 del 7 de julio de 2026, Diario Oficial 53547 del 8 de julio; agrega los artículos 2.2.3.4.1 a 2.2.3.4.6 al Decreto 1072 de 2015 ([compilación de la Alcaldía de Bogotá](https://www.alcaldiabogota.gov.co/sisjur//normas/Norma1.jsp?i=193639)) | Respuesta a "¿por qué ahora?". **No decir** que SAPHEN evita las medidas: el decreto actúa sobre riesgos reales, no sobre papeles. La frase "ya no basta el checklist documental" es de comentaristas en LinkedIn, no del decreto |
