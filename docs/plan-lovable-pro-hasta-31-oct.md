# Cómo aprovechar Lovable Pro hasta el 31 de octubre

**Contexto:** el plan Pro vence el 31/10/2026. El pitch es el 27/10. Después del 31 quedas en el plan gratis, con pocos créditos diarios.
**Regla de oro:** cambios pequeños antes del pitch, nada grande entre el 23 y el 27 (riesgo de romper el demo), y lo pesado para el piloto entre el 28 y el 31.

## Lo primero, hoy: conectar Lovable con GitHub

Es lo más valioso que puedes hacer con el Pro, y no gasta créditos.
- El código exportado que tienes en Descargas es del **1 de junio**: está desactualizado (no trae las cápsulas de capacitación, por ejemplo).
- Con GitHub conectado, el código actual queda a tu nombre, y después del 31 puedo revisarlo y editarlo aquí con Claude Code **sin gastar créditos de Lovable**. Los cambios se sincronizan solos con Lovable.
- En Lovable: **Settings → GitHub → Connect**, crea el repositorio y pásame el enlace o clónalo en esta carpeta.

## Calendario

| Fecha | Qué hacer en Lovable | Por qué |
|---|---|---|
| **Sáb 17 - dom 18** | GitHub. Prompts 1 a 4 (textos de la web, tono del bot, etiquetas internas) | Son cambios de texto: baratos y sin riesgo |
| **Lun 19 - mar 20** | Prompts 5 a 7 (datos de demo, respuesta sin información, flujo de capacitación). **Graba el clip de respaldo apenas funcione** | Es lo que se ve en el pitch |
| **Mié 21 - jue 22** | Prompt 8 (vista "Mis empresas"), solo si lo anterior quedó estable | Refuerza la promesa "un panel con todas tus empresas" |
| **Vie 23 - lun 26** | **Congelado:** ningún cambio al producto | Que nada se rompa antes del pitch |
| **Mar 27** | Pitch | |
| **Mié 28 - vie 31** | Prompts 9 a 12 (carpeta para inspección, política de datos, IA de pago, WhatsApp real). Antes de que venza el Pro: confirma que GitHub tiene la última versión y descarga una copia de la base de datos | Deja listo el piloto |

## Prompts listos para pegar

Un cambio por prompt: gasta menos créditos y, si algo sale mal, es fácil revertirlo.

**1. Textos de la página de inicio**
> En la página de inicio cambia solo los textos del hero. Etiqueta superior: "PARA CONSULTORES SST". Titular: "El empleado digital del consultor SST". Segunda línea, en cursiva y con el mismo degradado actual: "por WhatsApp." Subtítulo: "Evidencia, alertas de vencimiento y capacitaciones del SG-SST de todas tus empresas. El operario solo responde por WhatsApp." Elimina la frase "Sin consultores externos. Sin software nuevo." No cambies el diseño, los colores ni los botones.

**2. Sección Kaizen, Lean y Six Sigma**
> Oculta en la página de inicio la sección de Kaizen, Lean Flow y Six Sigma. No la borres del código; solo no la muestres. No modifiques las demás secciones.

**3. Tono del bot**
> En los prompts de todos los agentes y en los mensajes fijos del bot de WhatsApp, cambia el voseo ("tenés", "recordá", "sos", "querés", "podés") por tuteo neutro colombiano ("tienes", "recuerda", "eres", "quieres", "puedes"). Agrega a cada prompt de agente esta instrucción: "Escribe en español colombiano neutro, tuteando, sin voseo ni modismos regionales." No cambies la lógica.

**4. Etiquetas internas**
> En el panel "Tu empresa", sección "Lo que pasó hoy", no muestres nombres internos de agentes como ORCHESTRATOR o FALLBACK: muestra siempre "SAPHEN". En el copiloto, oculta el contador "Base de conocimiento (RAG) N chunks" para los usuarios que no sean administradores.

**5. Empresa de demostración**
> Crea una empresa de demostración ficticia: "Ferretería El Tornillo S.A.S.", 8 trabajadores, riesgo II, en Bogotá. Como tiene menos de 10 trabajadores, usa Vigía SST (no COPASST) y los 7 estándares mínimos de la Resolución 0312 de 2019. Carga 3 obligaciones próximas: un examen médico ocupacional periódico, la capacitación del mes y la autoevaluación anual de estándares mínimos (artículo 27 de la Resolución 0312). En los documentos de ejemplo, reemplaza cualquier nombre de empresa real por nombres ficticios.

**6. Cuando la IA no tiene la respuesta**
> Cuando el copiloto o un agente no tenga información verificada, en lugar de "No tengo información verificada sobre ese tema" responde: "Esa consulta la debe revisar tu consultor SST. Ya le dejé la pregunta en su panel." Crea además una tarea pendiente visible para el consultor en su panel, con la pregunta, la empresa y la fecha.

**7. Flujo de capacitación de punta a punta**
> Revisa de punta a punta el flujo de capacitación por WhatsApp: el consultor programa una cápsula, el trabajador la recibe, responde la pregunta de verificación y en el panel del consultor aparece como completada, con nombre, fecha y hora. Si algún paso falla, corrígelo sin cambiar el diseño. Al final dime qué pasos probaste.

**8. Vista "Mis empresas" del consultor**
> Crea una vista "Mis empresas" para el consultor: una tabla con todas sus empresas, el puntaje de cumplimiento de cada una, cuántas obligaciones vencen en los próximos 15 días y la fecha de la última evidencia recibida. Al hacer clic en una empresa se abre su panel. Usa el mismo estilo visual del resto de la app.

**9. Carpeta para inspección**
> En el panel de cada empresa agrega un botón "Descargar carpeta para inspección" que genere un PDF con: datos de la empresa, estándares que le aplican, capacitaciones realizadas con fecha y asistentes, evidencias recibidas (foto, fecha, hora y quién la envió) y obligaciones pendientes. Usa la librería jspdf que ya está en el proyecto.

*Por qué este:* Jennifer contó que el Ministerio revisa unas cosas en digital y otras en físico, y que antes de cada inspección ella reúne todo a mano.

**10. Política de tratamiento de datos (Ley 1581)**
> Crea la página /privacidad con la política de tratamiento de datos personales de SAPHEN AI según la Ley 1581 de 2012: responsable y correo de contacto, finalidades (gestión del SG-SST, recordatorios y evidencias por WhatsApp), tratamiento de datos sensibles de salud con autorización expresa, derechos del titular (conocer, actualizar, rectificar y suprimir), procedimiento para consultas y reclamos, y fecha de vigencia. Enlázala en el pie de página y en el paso de autorización al vincular WhatsApp.

*Ojo:* es un borrador. Pídele a alguien de la universidad (consultorio jurídico) que lo revise antes del piloto.

**11. IA de pago como principal** (solo después de activar la facturación en Google AI Studio)
> Cambia el orden de los proveedores de IA: usa primero GEMINI_API_KEY (Gemini directo) y deja el gateway de Lovable solo como respaldo. Mantén el manejo de errores 402 y 429 que ya existe.

**12. WhatsApp real** (después de registrar el número en Twilio)
> Cambia el remitente de WhatsApp del sandbox al nuevo número [número en formato +57…]. Quita de las instrucciones de vinculación el paso de enviar "join <código>". El webhook sigue siendo /api/public/twilio/whatsapp.

## Estado al 21/10 en la noche (informe de Lovable)

**Alerta:** los cambios se hicieron en **una copia del proyecto que empezó vacía**: sin usuarios, sin empresas, sin procesos programados y sin las 8 claves (Twilio, Gemini y otras). Además, Lovable dice que el flujo de capacitación por WhatsApp **no existe** en esa copia, aunque el prototipo que se le mostró a Jennifer el 11 de junio sí tenía cápsulas. **Confirmado (21/10):** la copia es un **remix del proyecto original**. Un remix copia el código, pero no la base de datos, los procesos programados ni las claves, y eso explica por qué arrancó vacía. El remix está conectado a GitHub en `AndrewMcClaren/saphen-ai` (privado; la cuenta `andresparada-dev` de este PC no tiene acceso). Falta confirmar si el original sí tiene el flujo de cápsulas y cuál de los dos proyectos está publicado en saphenai.lovable.app.

| Prompt | Estado en la copia |
|---|---|
| 1 a 6 | Hechos. La empresa de demostración existe, pero nadie la ve porque no hay usuarios |
| 7. Capacitación por WhatsApp | **No se pudo:** el flujo no existe en la copia |
| 8. Mis empresas | Hecho |
| 9. Carpeta para inspección | Hecho, **sin revisar el PDF** |
| 10. /privacidad | Hecho. Usa `privacidad@saphenai.com`: **confirmar que ese correo existe y recibe mensajes**; si no, la política incumple la Ley 1581 |
| 11 y 12. IA de pago y WhatsApp real | Pendientes: faltan las claves |
| 13. Vencidas | Hecho. El proceso diario corre a las 00:15 (hora de Bogotá); la primera vez es la noche del 21 |
| 14, 15 y 16 | Pendientes |

## Revisión del original (21/10 en la noche)

Lovable revisó el original (saphenai.lovable.app) sin cambiar nada. Resultado:

- **Ninguno de los 10 cambios del remix está en el original.** Sigue el "Sin consultores externos", el voseo, Kaizen visible, las etiquetas internas y "Universidad Demo SAS" como empresa de demostración.
- **Tiene datos:** 18 usuarios y 19 empresas, y 166 obligaciones vencidas que siguen como `pending`.
- **La causa de que las alertas no corran desde julio:** los 4 procesos programados se lanzan a tiempo, pero **las llamadas a la app devuelven 401 (acceso rechazado)**. Casi seguro el `CRON_SECRET` guardado en la base de datos no coincide con el del servidor. El panel de admin tiene justo el botón para eso: **"Sincronizar CRON_SECRET"**.
- **WhatsApp:** el último mensaje fue el 2 de julio. No se sabe si funciona hoy.
- **La capacitación por WhatsApp tampoco existe en el original.** Solo se procesan certificados de capacitación que llegan como documento. Confirmado: el pitch no la presenta como algo que ya funciona.
- **/privacidad** existe (versión anterior), pero el enlace desde el login apunta a `#`.
- **Claves del original (9):** `ADMIN_BOOTSTRAP_TOKEN`, `ADMIN_EMAILS`, `CRON_SECRET`, `GEMINI_API_KEY`, `LOVABLE_API_KEY`, `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_WHATSAPP_FROM`, `TWILIO_WHATSAPP_NUMBER`.

### Arreglos que no gastan créditos (hacer ya; sirven para cualquier camino)

1. **En el panel de admin del original, pulsar "Sincronizar CRON_SECRET".** Después, en la siguiente hora en punto, pedirle a Lovable que revise si el proceso de alertas de Vigía devolvió 200 en vez de 401.
2. **Probar el WhatsApp:** escribirle al número del sandbox desde tu celular. Si no responde, volver a unirte enviando `join <código>`; el código está en la consola de Twilio, en la sección del sandbox de WhatsApp.

## Decidido (22/10): el remix es el proyecto oficial

El original se quedó sin créditos y sin acceso (límite alcanzado). Consecuencias:
- No se puede pulsar "Sincronizar CRON_SECRET" ni copiar las claves del original: **todas las claves salen de su fuente** (tabla de abajo).
- El subdominio `saphenai` no se puede liberar: **el enlace de las slides 4 y 6 pasa a saphen-ai.lovable.app**.
- Al mover el webhook de Twilio al remix, el WhatsApp del original deja de responder. Es lo esperado.
- El original sigue publicado como respaldo; no se borra.

## Comparación que llevó a la decisión

| | Original (saphenai.lovable.app) | Remix (saphen-ai.lovable.app) |
|---|---|---|
| Cambios del 21/10 | Hay que repetir 10 prompts (**créditos**) | Ya los tiene |
| Claves | Ya están | Hay que ponerlas. Se consiguen: Twilio (SID, token y números) en la consola de Twilio; `GEMINI_API_KEY` se crea en Google AI Studio; `CRON_SECRET` y `ADMIN_BOOTSTRAP_TOKEN` se pueden generar nuevos; `ADMIN_EMAILS` es tu correo; `LOVABLE_API_KEY` la pone Lovable Cloud |
| Datos | 18 usuarios, 19 empresas (en su mayoría de prueba) | Vacío, solo la empresa de demostración |
| URL del pitch | Ya es la del pitch | Hay que publicar y mover el subdominio o cambiar el enlace en las slides |
| GitHub | Sin conectar | Conectado |
| Procesos programados | Existen, pero con error 401 | Solo el de vencidas; faltan los de alertas (prompt 18) |

**Regla para decidir:** si te alcanzan los créditos para 10 prompts, el **original** (menos configuración y la URL ya es la del pitch). Si no, el **remix** (las claves se pueden conseguir y ahorras los créditos). En ambos casos el otro proyecto no se borra hasta después del pitch.

## Si se escoge el remix
### Pasos (jueves 22, antes del congelamiento)

| # | Quién | Qué |
|---|---|---|
| 1 | Tú, en Lovable | Guardar en el remix las claves que pide Lovable (ver la tabla de arriba para saber de dónde sale cada una). Se ponen en el formulario de claves de Lovable, nunca en el chat |
| 2 | Tú | Crear tu cuenta en el remix y pedirle a Lovable que te asigne "Ferretería El Tornillo S.A.S." (prompt 17) |
| 3 | Lovable | Crear los procesos programados que tenía el original (prompt 18) |
| 4 | Tú, en Twilio | En la configuración del sandbox de WhatsApp, cambiar la URL del webhook por la del remix: `https://saphen-ai.lovable.app/api/public/twilio/whatsapp` |
| 5 | Tú | Probar de punta a punta: mandar una foto por WhatsApp y ver que aparece como evidencia en el panel. Si funciona, **tomar la captura limpia para la slide 4 y grabar el clip de respaldo** |
| 6 | Tú, en Lovable | **Publicar el remix:** hoy saphen-ai.lovable.app responde "No working published build found yet", así que nadie puede verlo. Si Lovable deja cambiar el subdominio, liberar `saphenai` en el original (por ejemplo, ponerle `saphenai-v1`) y asignárselo al remix. Si no, cambiar el enlace en las slides 4 y 6 por saphen-ai.lovable.app |
| 7 | Tú | Descargar el PDF de la carpeta para inspección (prompt 9) y revisarlo, o pasármelo |

**Si el WhatsApp no queda funcionando el jueves en la noche:** el pitch va sin demo en vivo, solo con las slides (en Ideación basta con el prototipo conceptual), y el enlace de las slides apunta a saphen-ai.lovable.app, que ya tiene el mensaje correcto.

**17. Asignar la empresa de demostración**
> Ya creé mi cuenta con el correo [tu correo]. Asígname como consultor de "Ferretería El Tornillo S.A.S." y verifica que la veo en "Mis empresas". No cambies nada más.

**18. Procesos programados**
> En este proyecto no existen los procesos programados que tenía el proyecto original. Ya guardé las claves. Crea los procesos que necesita la app para funcionar: las alertas de vencimiento por WhatsApp a los contactos de cada empresa y las alertas de Vigía SST, además del proceso diario de vencidas que ya creaste. Al final dime cuáles creaste, a qué hora corre cada uno y cómo veo si corrieron.

### Prompts 19 a 21 (para el remix, 22/10)

**19. Verificar el flujo de evidencia por WhatsApp**
> Ya guardé las claves de Twilio. Revisa de punta a punta el flujo de evidencia por WhatsApp, sin enviar mensajes a nadie todavía: dime la URL exacta del webhook que debo poner en el sandbox de Twilio, confirma que responde rápido aunque la IA tarde (si no, haz que responda de inmediato y procese el mensaje después) y que no guarda dos veces el mismo mensaje si Twilio lo reenvía (usa el MessageSid). Al final dime qué probaste y qué falta.

**20. Estados y textos en español**
> En los paneles que ve el consultor o la empresa, muestra los estados y la recurrencia en español (pendiente, vencida, cumplida; mensual, trimestral, semestral, anual) y oculta los nombres internos como "inspecciones_seguridad". No cambies el diseño ni la lógica.

**21. Revisar la seguridad del panel de administración (solo revisar)**
> No cambies nada: solo revisa y respóndeme. ¿Un usuario que no es superadmin puede abrir /admin o llamar a sus funciones? ¿La service role de la base de datos se usa solo en el servidor? ¿Un consultor puede ver datos de una empresa que no tiene asignada? Si encuentras un problema, descríbelo y propón la corrección, pero no la apliques.

**22. Hero de la página de inicio con la estructura de AX1** (después de los prompts 17 a 19; es solo texto)
> En la página de inicio cambia solo los textos del hero. Etiqueta superior: "PARA CONSULTORES SST". Titular: "Cumplimiento SST automatizado con IA". Subtítulo: "El seguimiento repetitivo del SG-SST de todas tus empresas, hecho por WhatsApp." Texto debajo: "SAPHEN les pide la evidencia a tus trabajadores, la archiva con fecha, te avisa cada vencimiento y deja la carpeta de cada empresa lista para la inspección." Botón principal: "Solicitar demo". No cambies el diseño, los colores ni las demás secciones.

*Por qué no "Todo el cumplimiento normativo":* hoy SAPHEN solo cubre SST, y sin la capacitación por WhatsApp. AX1 tampoco promete "toda la contabilidad": promete "todo el trabajo contable **repetitivo**" y enseguida enumera las tareas.

### La capacitación por WhatsApp

Lovable dice que el flujo de capacitación (cápsulas, envío al trabajador, pregunta de verificación y registro) **no existe en el código**. Como el remix copia el código del original, lo más probable es que el original tampoco lo tenga, y que lo que se le mostró a Jennifer en junio fueran mensajes del agente, no un flujo completo. **Compruébalo en el original.** Mientras tanto, el pitch no presenta la capacitación como algo que ya funciona. Construirla queda para después del 27 (prompt 7).

## Correcciones del panel (salieron de la revisión del 21/10)

Van **antes** del prompt 8, el miércoles 21 o el jueves 22. Son errores que un consultor o un jurado notaría.

**13. Obligaciones vencidas**
> En la pestaña SGSST de cada empresa, cuando la fecha de vencimiento de una obligación ya pasó y no tiene evidencia, muestra el estado "Vencida" en rojo, no "pending". Cuando una obligación recurrente (mensual, trimestral, semestral, anual) se cumple o se vence, crea la siguiente con la nueva fecha. Revisa que el proceso programado (cron) que hace esto esté corriendo, y dime cuándo corrió por última vez.

*Por qué:* hoy, 21 de octubre, la "Inspección general de seguridad" del 6 de julio sigue en "pending". Las alertas de vencimiento son uno de los tres trabajos de SAPHEN, y no están funcionando.

**14. Obligaciones según el tamaño de la empresa**
> Las obligaciones que se crean para cada empresa deben depender del número de trabajadores y del nivel de riesgo, según la Resolución 0312 de 2019. Si la empresa tiene 10 trabajadores o menos, usa "Vigía SST" en lugar de COPASST (la reunión mensual del COPASST no aplica). Muestra en la ficha de la empresa cuántos estándares mínimos le aplican (7, 21 o 62). No cambies el diseño.

*Por qué:* "Industrial Manufactura" tiene 1 empleado y el sistema le asigna reunión mensual del COPASST.

**15. Multa potencial**
> Oculta la columna "Multa potencial" en el panel de administración y en el panel de la empresa hasta que la validemos. No borres el cálculo del código.

*Por qué:* hoy muestra 10 salarios mínimos ($17.509.050) para empresas de 1 empleado. Según el Decreto 472 de 2015, el tope para una microempresa en una inspección es de 5 salarios (unos $8,75 millones). Una cifra inflada en un producto de cumplimiento le quita credibilidad. Además, desde el Decreto 2642 de 2022 las multas se calculan en UVT.

**16. Limpiar las empresas de prueba**
> En el panel de administración agrega un filtro "Ocultar empresas de prueba" activado por defecto. Marca como prueba "RLS Co A", "RLS Co B", "Universidad Demo SAS" y "Universidad Santo Tomás S.A.S.". En los paneles que ve el consultor o la empresa, muestra los estados y la recurrencia en español (pendiente, vencida, cumplida; mensual, trimestral, semestral, anual) y oculta los nombres internos como "inspecciones_seguridad".

*Por qué:* la universidad aparece como empresa cliente, y los jurados del pitch son de esa universidad. No conviene que la vean como cliente si no lo es.

## Lo que falta y no depende de Lovable

| Pendiente | Dónde | Costo |
|---|---|---|
| Activar la facturación de Gemini (para el prompt 11) | Google AI Studio | ~US$10/mes de tope |
| SIM prepago y registro del número como remitente de WhatsApp (para el prompt 12) | Twilio y Meta Business | ~$10.000 y ~US$10/mes |
| Aprobar las plantillas de utilidad (recordatorios y vencimientos) | Meta, desde Twilio | Gratis |
| Confirmar si el proyecto usa Lovable Cloud o un Supabase propio | Panel de Lovable | Define si pagas Supabase Pro |
| Un consultor para el piloto (Jennifer: 3 empresas) | LinkedIn o WhatsApp | Tiempo |
| Revisión de la política de datos | Consultorio jurídico de la universidad | Gratis |
| Slides 2 y 3 con lo de la entrevista, y la frase de los pilotos | Pitch | Lo dejaste en espera |

## Después del 31 de octubre

- Con GitHub conectado, sigo los cambios aquí, desde el repositorio, sin créditos.
- Con el plan gratis de Lovable usa solo los créditos diarios para cosas visuales pequeñas.
- Si el piloto arranca con un consultor real, vuelve a contratar el Pro, US$25 al mes (está en el escenario B de `docs/inversion-stack-piloto.md`).
