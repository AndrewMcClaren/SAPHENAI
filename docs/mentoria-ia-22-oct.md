# Mentoría "Inteligencia artificial aplicada a los negocios" — jueves 22 de octubre, 9:00 a 10:00 a. m.

**Mentor:** Julián David Pareja Garzón · **Modalidad:** 100% virtual · **Es obligatoria:** faltar a una mentoría programada es causal de descalificación de Santoto Emprende. Conéctate 5 minutos antes.

**Para qué es esta hora:** salir con **3 decisiones concretas** sobre la IA de SAPHEN y una frase para explicarla en el pitch. No para recibir una clase general de IA.

**Ojo con el enfoque del mentor:** la mentoría es de IA aplicada **a los negocios**, así que puede que no sea un experto técnico. Empieza por las preguntas de negocio (bloque A). Las técnicas (bloque B) solo si ves que domina el tema; si no, guárdalas para el ingeniero de sistemas.

---

## Agenda (60 minutos)

| Minutos | Qué | Lo que haces tú |
|---|---|---|
| 0-5 | Contexto | Lees el resumen de abajo, en menos de 1 minuto |
| 5-12 | Demo | Muestras el clip del WhatsApp (o el prototipo) **solo con los 3 trabajos** |
| 12-45 | Preguntas | Bloque A completo; bloque B si hay tiempo y el mentor domina el tema |
| 45-55 | Pitch | Le dices tu frase sobre la IA y le pides que la mejore |
| 55-60 | Cierre | Resumes las 3 decisiones y pides un contacto |

## Contexto para leerle (menos de 1 minuto)

> "SAPHEN AI es un asistente por WhatsApp para consultores en seguridad y salud en el trabajo que asesoran a varias micropymes. Hace tres cosas: recoge la evidencia que mandan las empresas, avisa los vencimientos y envía capacitaciones cortas a los trabajadores. Tengo un prototipo funcional, pero todavía nadie lo usa ni paga. Esta semana estoy hablando con consultores para validar el problema; lo que he aprendido es que el consultor ya se arregla con WhatsApp y Drive, así que el problema le duele, pero no siempre lo suficiente para pagar. Quiero que la IA sea lo que haga la diferencia, y no sé bien dónde ponerla."

**Si el mentor pregunta por la parte técnica:** la app está hecha en Lovable (TanStack Start sobre Cloudflare Workers), con base de datos Supabase. La IA es Gemini: primero pasa por el gateway de Lovable y, si falla, va a una clave directa de Gemini. El WhatsApp corre sobre el sandbox de Twilio.

## Bloque A — Preguntas de negocio (prioridad)

**A1. ¿Dónde aporta la IA y dónde basta una regla?**
> "De los tres trabajos (evidencia, vencimientos y capacitaciones), ¿cuál necesita IA de verdad y cuál es solo un recordatorio programado? No quiero vender como IA algo que hace un Excel."

*Mi hipótesis, para contrastar con él:* las alertas de vencimiento son reglas. La IA sirve para leer la foto o el documento que manda el trabajador, sacar la fecha y clasificarlo en la carpeta correcta, y para responderle al trabajador o al representante legal en lenguaje sencillo.

**A2. ¿Qué hace defendible un producto así?**
> "Si cualquiera puede conectar WhatsApp con un modelo de IA en un fin de semana, ¿qué me protege? ¿Los datos que se acumulan por consultor, el conocimiento de la norma, el canal de consultores?"

**A3. ¿Cómo convierto una vitamina en un analgésico?**
> "Hoy el consultor tolera el problema. Le duele de verdad en tres momentos: antes de una inspección, cuando llega a su tope de clientes y cuando un cliente queda mal. ¿Has visto productos de IA que se vendan atados a un momento así?"

Si pregunta por qué crees que es una vitamina, la explicación está en `validacion-problema-cumplimiento.md`.

**A4. ¿Cómo mido el ahorro en el piloto?**
> "En el piloto quiero demostrar cuántas horas al mes le ahorro al consultor por cliente. ¿Cómo lo medirías sin depender de que el consultor lleve un registro?"

**A5. ¿Cómo le pongo precio a un producto de IA?**
> "Pienso cobrarle al consultor por número de empresas: $350.000 al mes por 10. AX1, que hace contabilidad con IA, cobra desde $99.000. ¿Cobro por empresa, por uso o por resultado?"

## Bloque B — Preguntas técnicas (si el mentor domina el tema)

**B1. Que la IA no invente normas.**
> "Responde preguntas sobre la Resolución 0312 y el Decreto 1072. Si se equivoca en una norma, el que queda mal es el consultor. ¿Cómo lo controlo? Pensaba en tres cosas: que cite el artículo, que cuando no sepa le pase la pregunta al consultor y armar una prueba con 30 preguntas reales de consultores."

**B2. Datos de salud de los trabajadores.**
> "El SG-SST maneja datos de salud, que son sensibles según la Ley 1581. ¿Basta con la API de pago de Gemini, que no usa los datos para entrenar, o debería anonimizar antes de enviarlos al modelo, o usar Vertex AI?"

**B3. Que el demo no falle.**
> "En un demo el agente no respondió y tuve que cortar el video. ¿Qué es lo mínimo para que sea confiable: reintentos, un modelo de respaldo, una respuesta automática mientras procesa?"

## Bloque C — La frase del pitch

Dile tu frase y pídele que la mejore:

> "SAPHEN usa IA para convertir lo que el trabajador manda por WhatsApp (una foto, un documento, una respuesta) en evidencia ordenada en la carpeta del consultor, con fecha y lista para una inspección."

Pregúntale: "¿Suena a 'un chatbot más'? ¿Qué cambiarías para que un jurado lo vea como algo defendible?"

## Cierre (5 minutos)

1. **Resume en voz alta:** "Me llevo tres decisiones: [1], [2] y [3]. ¿Es así?"
2. **Pide un contacto:** "¿Conoces a alguien que trabaje en SST, en una ARL o en una empresa de tecnología para SST con quien me sirva hablar?"
3. **Pide permiso para seguir:** "¿Te puedo escribir después del pitch para contarte cómo nos fue en el piloto?"

## Qué llevar listo

- [ ] El enlace de la reunión, probado antes de las 9:00.
- [ ] El clip del WhatsApp. **Si todavía no está grabado**, muestra el prototipo en vivo (saphenai.lovable.app) y prueba el flujo antes, a las 8:30.
- [ ] Este documento abierto para tomar notas.
- [ ] Lo que salga de la llamada con Jahir de hoy, martes 20: el dato más fuerte que te dio.

## Notas de la mentoría (llenar al terminar)

| | |
|---|---|
| Decisión 1 | |
| Decisión 2 | |
| Decisión 3 | |
| Frase del pitch, mejorada | |
| Contacto que ofreció | |
| Lo que no esperaba | |
