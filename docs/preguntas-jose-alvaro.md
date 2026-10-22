# Preguntas para el profesor José Álvaro Rodríguez Botero

**Quién es:** ingeniero de sistemas y computación con más de 20 años en desarrollo de software, magíster en ciencia de datos (Universitat Oberta de Catalunya) y miembro del capítulo DAMA Colombia desde 2022. Hoy trabaja en gobierno de datos. Domina extracción de datos (web scraping, servicios web), procesos ETL (Airflow, Azure Data Factory, entre otros), modelos predictivos, Power BI y Tableau, y bases SQL y NoSQL (MongoDB, Redis, Neo4j).

**No es la mentoría del concurso:** es una conversación aparte con tu profesor. Las preguntas del mentor ingeniero de sistemas de Santoto Emprende siguen en `plan-5-dias-santoto.md` (Día 2).

**Para qué sirve hablar con él:** no es cliente. Es el experto que te puede ayudar con tres cosas que hoy son débiles: **la cifra del mercado** (la más floja del pitch), **el manejo de datos de salud** (lo que bloquea el piloto) y **cómo guardar la evidencia** para que valga ante una inspección.

**Cómo usar este documento:** si hay poco tiempo, haz solo las 3 marcadas con ★. No le preguntes todo: escoge según hacia dónde vaya la conversación.

---

## 1. La cifra del mercado: lo más útil antes del pitch ★

Hoy el pitch dice "~10.000 consultores independientes". Es una **estimación propia**: un 6% de las 171.571 licencias SST de MinSalud (dato de una fuente secundaria). Es la cifra que más fácil te tumba un jurado. Él extrae datos de fuentes públicas.

> **★ "Necesito estimar cuántos consultores SST independientes hay en Colombia. Tengo las 171.571 licencias de MinSalud, pero una persona puede tener varias. ¿Qué fuentes públicas cruzarías para sacar un número defendible: el módulo de consulta de licencias, datos abiertos, el RUES por actividad económica?"**

- "¿Cómo quitarías los duplicados de personas con varias licencias?"
- "¿Qué se puede extraer de forma legal y qué no, si son datos de personas?" (su experiencia en gobierno de datos importa aquí)
- "Si no alcanzo a tener el dato antes del 27, ¿cómo explico la estimación sin que suene inventada?"

## 2. Datos de salud y gobierno de datos: lo que bloquea el piloto ★

El SG-SST maneja datos de salud de los trabajadores (exámenes médicos, incapacidades), que son **datos sensibles** según la Ley 1581 de 2012. Hoy el prototipo manda información a un modelo de IA externo (Gemini).

> **★ "Voy a manejar datos de salud de trabajadores y mandarle documentos a un modelo de IA. Desde el gobierno de datos, ¿qué es lo mínimo que tengo que tener resuelto antes de cargar datos reales en un piloto con 3 consultores?"**

- "¿Qué datos debería separar o anonimizar antes de enviarlos al modelo? Por ejemplo, ¿le mando el examen médico completo o solo la fecha y el tipo?"
- "¿Cómo clasifico qué dato es sensible, cuál es personal y cuál no, sin volverlo un proyecto de seis meses?"
- "¿Quién es el responsable y quién el encargado del tratamiento: la pyme, el consultor o SAPHEN?"

## 3. La evidencia que vale ante una inspección ★

Jennifer dijo: *"para ellos lo que no está documentado no existe"*. Si SAPHEN guarda la evidencia, tiene que poder demostrar **quién la mandó, cuándo y que nadie la cambió**.

> **★ "¿Cómo diseñarías el registro de cada evidencia (foto, documento, asistencia) para que sirva ante el Ministerio o la ARL? Pensaba guardar un hash con la fecha y la hora de cada archivo. ¿Es suficiente o hace falta algo más?"**

- "¿Qué metadatos mínimos guardarías por evidencia: quién, cuándo, de qué empresa, qué obligación cumple?"
- "Hoy el consultor guarda todo en carpetas de Drive. ¿Lo dejo en Drive y guardo solo el registro en mi base de datos, o copio los archivos?"

## 4. El modelo de datos

La visión de SAPHEN es un mapa de cada empresa con cuatro tipos de elementos: **procesos, personas, obligaciones y evidencias**, conectados entre sí (`analisis-cerebro-operativo-recurrencia.md`). Él trabaja con Neo4j, una base de datos de grafos.

> "Para conectar obligaciones, personas y evidencias, ¿vale la pena una base de grafos como Neo4j, o con Postgres (Supabase) me alcanza para un piloto de 3 consultores y 9 empresas?"

- "¿Cómo modelarías la norma (Resolución 0312, Decreto 1072) para que el sistema sepa qué obligaciones le aplican a cada empresa según su tamaño y riesgo?"

**Ojo:** es fácil entusiasmarse aquí. La decisión ya tomada es que el "cerebro operativo" es visión, no producto. Úsalo para saber si Postgres basta por ahora, no para empezar a construir el grafo.

## 5. Extraer datos de lo que llega por WhatsApp

Lo que manda el trabajador (fotos de documentos, listas de asistencia, exámenes) es desordenado. La IA tiene que sacar la fecha, el tipo de documento y a qué obligación corresponde.

> "Si tuvieras que extraer la fecha y el tipo de documento de fotos tomadas con celular, ¿cómo medirías si la extracción es confiable? ¿Con qué porcentaje de aciertos le darías el visto bueno para un piloto?"

- "¿Qué haría el sistema cuando no está seguro: pedirle confirmación al trabajador o pasárselo al consultor?"

## 6. Medir el piloto

La única métrica que importa es: **consultores que usan SAPHEN cada semana con al menos una empresa real**. Además quieres demostrar cuántas horas se ahorra cada consultor.

> "¿Qué eventos registrarías desde el primer día para medir el uso semanal y el tiempo ahorrado, sin pedirle al consultor que llene nada?"

- "¿Armarías un tablero en Power BI para el consultor o es demasiado para un piloto?"

## 7. Mantener la norma al día (para después)

Las normas de SST cambian. Él sabe extraer datos de fuentes web.

> "¿Cómo detectarías automáticamente un cambio en la normativa SST: el Diario Oficial, la página del Ministerio de Trabajo, un boletín?"

**Esto no es para antes del pitch.** Solo si la conversación da para eso.

## Si sobra tiempo: preguntas técnicas del plan

Son para el mentor ingeniero del concurso (`plan-5-dias-santoto.md`, Día 2), pero si esa mentoría no las cubre, puedes hacérselas a él:

- "Para pasar a WhatsApp Business real, ¿Twilio de pago o la API de Meta directa?"
- "El demo falló una vez porque el agente no respondió. ¿Cómo lo hago confiable?"
- "Si un jurado pregunta por la arquitectura, ¿cómo la explico en una frase?"

## Cierre

1. **Resume:** "Me llevo [la fuente para la cifra], [lo mínimo de datos sensibles] y [cómo registrar la evidencia]. ¿Es así?"
2. **Pide algo concreto:** "¿Le puedo mostrar en una semana cómo quedó el registro de evidencias, para que me diga si cumple?"
3. **Pide un contacto:** "¿Conoce a alguien en DAMA o en la universidad que trabaje con datos de salud ocupacional o con una ARL?"

## Notas (llenar al terminar)

| | |
|---|---|
| Fuente para la cifra de consultores | |
| Lo mínimo para manejar datos de salud | |
| Cómo registrar la evidencia | |
| ¿Postgres basta? | |
| Contacto que ofreció | |
| Próximo paso acordado | |
