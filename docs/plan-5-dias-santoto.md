# Plan de 5 días para llegar al pitch del 27 de octubre

**Días:** lunes 19 a viernes 23 de octubre de 2026. El 23 terminan las mentorías.
**Pitch:** martes 27 de octubre, virtual ante jurados, 2 minutos.
**Cómo se gana:** el ganador de la sede Bogotá es el de mayor puntaje en el pitch. Los criterios de Ideación son problema, propuesta de valor, prototipo, mercado, ODS, comunicación, liderazgo, convicción y tiempo.

**Las mentorías:** puse la del ingeniero de sistemas el martes y la del coordinador el jueves. Si tus fechas son otras, mueve esos bloques, pero mantén el orden: el ingeniero ayuda a dejar firme el producto y el demo, y el coordinador debe ver el pitch casi terminado.

**Regla del TDR:** faltar a una mentoría programada es causal de descalificación. Confirma hoy que tienes todas agendadas.

---

## Día 1 — lunes 19: evidencia y contacto con consultores

| Bloque | Tarea | Resultado |
|---|---|---|
| Mañana (1 h) | Escríbeles a las 2 consultoras de los pilotos: cuántas empresas manejan, si mantienen el compromiso de piloto y si te dejan mencionarlas | Respuestas por escrito (captura o correo) |
| Mañana (30 min) | Ajusta tu perfil de LinkedIn (Paso 1 de `docs/guia-linkedin-consultores.md`) | Perfil listo |
| Tarde (1,5 h) | Busca y arma la lista de 40 consultores; envía las primeras 20-25 invitaciones (Pasos 2-4) | Hoja de seguimiento con 40 nombres |
| Tarde (1 h) | Prepara la mentoría del ingeniero: diagrama de una página con Lovable, Supabase, Gemini y Twilio, más las preguntas de abajo | Diagrama y preguntas |
| Noche (30 min) | Conecta Lovable con GitHub para que el código sea tuyo | Repositorio creado |

## Día 2 — martes 20: mentoría con el ingeniero de sistemas y demo de respaldo

**Llévale:** el diagrama, la sección 1 de `docs/evaluacion-stack-rivales-fundraising.md` y estas preguntas:

1. Para pasar a WhatsApp Business real, ¿Twilio de pago o la API de Meta directa? ¿Qué es más simple para un piloto con 3 consultores?
2. Para no exponer datos de salud de los trabajadores, ¿Gemini de pago o Vertex AI? ¿Qué tendría que cambiar en el código?
3. El demo ya falló una vez porque el agente no respondió. ¿Cómo lo hago confiable (reintentos, respuestas de respaldo, límites)?
4. ¿Supabase con Lovable aguanta 750 empresas? ¿En qué punto habría que salir de Lovable?
5. ¿Qué tan difícil es guardar un hash con fecha de cada evidencia (historial que no se puede alterar)?
6. Si un jurado pregunta por la arquitectura, ¿cómo la explico en una frase?

**Sale de la mentoría:** 3 cambios técnicos priorizados y una frase para el jurado. No implementes nada grande antes del 27; anota todo para después.

| Bloque | Tarea | Resultado |
|---|---|---|
| Después de la mentoría (1,5 h) | Graba la pantalla del flujo de WhatsApp funcionando: el operario recibe la alerta, responde con foto y la evidencia aparece en el panel | Clip de 30-45 s de respaldo por si el demo en vivo falla |
| Tarde (45 min) | LinkedIn: responde a quienes aceptaron (Paso 5), agenda llamadas y envía 15-20 invitaciones más | 2-4 llamadas agendadas |

## Día 3 — miércoles 21: conversaciones y pitch v2

| Bloque | Tarea | Resultado |
|---|---|---|
| Mañana y tarde | 2-3 llamadas con consultores (Paso 6 de la guía). Anota cuántas empresas manejan y pide permiso para citarlos | Notas y citas autorizadas |
| Tarde (1 h) | Actualiza las slides con lo que te dijeron: "Hablamos con N consultores: manejan entre X y Y empresas". Si el número no es 10-15, cámbialo | Pitch v2 |
| Noche (1 h) | Ensaya el guion de `docs/analisis-estrategico-integral.md` (Parte 4) 5 veces con cronómetro. Grábate al menos una vez y mírate | Tiempo entre 1:45 y 1:55 |

## Día 4 — jueves 22: mentoría de IA y mentoría con el coordinador

**Mentoría confirmada: "Inteligencia artificial aplicada a los negocios"**, con Julián David Pareja Garzón, de 9:00 a 10:00 a. m., 100% virtual. Si Julieth acepta el jueves de 7 a 8 a. m., no se cruzan. Confirma a qué hora es la del coordinador.

**La preparación completa (agenda, contexto, preguntas y cierre) está en `docs/mentoria-ia-22-oct.md`.** Resumen de las preguntas iniciales:

1. "Mi IA responde preguntas de norma SST. ¿Cómo evito que invente una respuesta? Hoy, cuando no sabe, debería pasarle la pregunta al consultor."
2. "Manejo datos de salud de trabajadores. ¿Gemini de pago es suficiente, o debería mirar otra opción?"
3. "En 2 minutos de pitch, ¿cómo explico la IA sin que suene a 'un chatbot más'? ¿Qué hace que un jurado lo vea como algo defendible?"
4. "¿Cómo mido si la IA le está ahorrando tiempo de verdad al consultor durante el piloto?"
5. Muéstrale el clip del WhatsApp y pregúntale qué le cambiaría.

**Mentoría con el coordinador de emprendimiento y social**

**Llévale el pitch v2 y haz los 2 minutos en vivo.** Después, pregúntale:

1. Cambié los títulos de la plantilla por los nombres de los criterios del jurado ("El problema", "Propuesta de valor", "Mercado, prototipo y visión"). ¿Eso cumple con "usar la plantilla suministrada", o debo volver a los títulos originales?
2. Con la rúbrica en la mano: ¿qué criterio quedó más débil?
3. ¿Está bien conectar con el ODS 8 (meta 8.8) y el 16, o es mejor uno solo y más profundo?
4. ¿Cómo es el formato virtual? ¿Se puede compartir pantalla y mostrar un clip corto? ¿Hay preguntas después de los 2 minutos?
5. ¿Se puede actualizar la descripción pública de SAPHEN en la plataforma? Todavía dice "cuatro agentes de IA".
6. ¿La universidad tiene docentes, egresados o aliados en SST (o contactos en ARL) a los que me pueda presentar?
7. El TDR dice que los ganadores con impacto social y ODS tienen apoyo para ENACTUS 2027. ¿Qué haría falta para aplicar?

| Bloque | Tarea | Resultado |
|---|---|---|
| Después de la mentoría (1 h) | Anota cada comentario y decide cuáles aplicar | Lista de cambios para el viernes |
| Tarde | 1-2 llamadas más con consultores | Más evidencia |
| Noche (1 h) | Repasa las 6 preguntas probables de `docs/verificacion-cifras-pitch.md` y responde cada una en voz alta en menos de 20 segundos | Respuestas listas |

## Día 5 — viernes 23: versión final y prueba técnica

| Bloque | Tarea | Resultado |
|---|---|---|
| Mañana (1,5 h) | Aplica los comentarios del coordinador. Exporta el PPTX final y el PDF | Pitch final |
| Mañana (30 min) | Si algún consultor mostró dolor fuerte, pídele la prueba con 3 empresas. Si acepta, súmalo a la slide 4 | Posible tercer piloto |
| Tarde (1 h) | Ensayo técnico del formato virtual: cámara a la altura de los ojos, luz de frente, micrófono, internet, compartir pantalla con el PDF y el clip abiertos, datos del celular como respaldo | Lista de chequeo técnica en verde |
| Tarde (30 min) | Confirma la hora exacta del pitch y el enlace con los organizadores | Hora y enlace confirmados |

## Fin de semana y lunes 26

- **Sábado y domingo:** 3 ensayos completos por día, como máximo. Uno frente a otra persona que no conozca el proyecto: si no puede repetir qué hace SAPHEN en una frase, ajusta el arranque.
- **Lunes 26:** un solo ensayo con la configuración técnica real. Duerme bien.
- **Martes 27:** conéctate 15 minutos antes, con el PDF y el clip abiertos.

---

## Checklist de cada criterio del jurado

Márcalo el viernes. Si algo queda en "no", es lo primero que hay que arreglar.

| Criterio | Qué tiene que pasar | ¿Listo? |
|---|---|---|
| Problema | El jurado entiende en 30 segundos quién sufre y cuánto le cuesta | |
| Propuesta de valor | Una frase: "el empleado digital del consultor SST", con un número de retorno | |
| Prototipo | Mencionas que funciona y tienes el clip listo para mostrar | |
| Mercado | Sabes explicar de dónde salen los 10.000 consultores y los $84.000 millones | |
| ODS | Conectas con la meta 8.8 en una frase, sin rodeos | |
| Comunicación | Slides legibles y voz clara en video | |
| Liderazgo | Hablas de decisiones que ya tomaste: cambiar de cliente a consultor, hablar con consultores | |
| Convicción | Respondes las 6 preguntas probables sin dudar | |
| Tiempo | Terminas entre 1:45 y 1:55 en todos los ensayos | |

## Lo que no hay que hacer esta semana

- Reconstruir el stack o agregar funciones nuevas. El prototipo actual alcanza para Ideación.
- Cambiar el modelo de negocio por lo que diga una sola persona. Anota y decide con evidencia.
- Inventar o redondear hacia arriba un dato que no puedas respaldar. Todo número tiene que estar en `docs/verificacion-cifras-pitch.md`.
