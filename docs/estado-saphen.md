# Estado de SAPHEN AI — para retomar desde otra cuenta

**Actualizado:** 21 de octubre de 2026. **Plan del jueves 22:** `docs/plan-jueves-22-oct.md`. **Empieza aquí:** abre la sesión en `C:\Users\us\Videos\saphen` y lee este archivo, `CLAUDE.md` y `.agents/product-marketing.md`.

## Dónde estamos

SAPHEN AI es un asistente por WhatsApp que le ordena el SG-SST al **consultor SST independiente**: evidencia, alertas de vencimientos y capacitaciones de todas sus micropymes. Hay un **prototipo que funciona en demo** (web, panel y bot), pero todavía **nadie lo usa ni paga**. Hay dos entrevistas documentadas: Jennifer (vitamina) y Jahir (rojo: no pagaría porque ya resuelve con Gemini). El próximo hito es el **pitch de Santoto Emprende el martes 27 de octubre**: virtual, 2 minutos, y gana la sede Bogotá el mayor puntaje del pitch. El premio son $900.000.

## Decisiones tomadas

| # | Decisión | Por qué | Detalle |
|---|---|---|---|
| 1 | Vender al consultor, no a la pyme | Un consultor trae varias empresas (Jahir: 7). AX1 aplica el mismo método con contadores, aunque también le vende a empresas (`ax1-y-competencia-sst.md`) | `analisis-estrategico-integral.md` |
| 2 | Primero cumplimiento SST; el "cerebro operativo" es visión, no producto | Es lo que duele hoy y se puede cobrar pronto | ídem, Parte 1 |
| 3 | Producto recortado a 3 trabajos: capacitaciones mensuales por WhatsApp, evidencia ordenada en el Drive del consultor y alertas de vencimientos | Son los dolores que contó Jennifer. Tributario, contratos, Kaizen, Brain y ERP quedan fuera por ahora | `entrevista-jennifer-notas.md`, `estado-producto-pg.md` |
| 4 | Mensaje: "ayudamos al consultor, no lo reemplazamos" | La web y el video dicen "sin consultores externos" y espantan al cliente | `analisis-video-postulacion.md` |
| 5 | Precio por portafolio (hipótesis): Starter $350.000 (10 empresas), Pro $700.000 (25), Scale $1.200.000 (50) | Retorno de 7 a 19 veces para el consultor | `deck-saphen.md` |
| 6 | Solo cifras verificadas en el pitch | Ya hubo errores: "58% no cumple", "500 SMMLV", "600.000 pymes" | `verificacion-cifras-pitch.md` |
| 7 | Seguir con Lovable y Supabase en el piloto, pero antes de tocar datos reales: Gemini de pago como principal, WhatsApp fuera del sandbox y cumplimiento de la Ley 1581 | El nivel gratis de Gemini usa los datos, y el SG-SST maneja datos de salud. Cuesta $208.000 por 3 meses sin premio o $455.500 con premio | `inversion-stack-piloto.md` |
| 8 | Una sola métrica: consultores que usan SAPHEN cada semana con al menos una empresa real | Hoy es 0. Metas: 1 antes del 27/10, 3 a mediados de noviembre y primer pago antes de fin de noviembre | `estado-producto-pg.md` |
| 9 | Se desinstaló la skill `agent-reach`; las demás se escanearon con SkillSpector | Usaba cookies de sesión, instalaba paquetes sin versión fija y se activaba sola. El resto fueron falsos positivos | — |

## Pendientes antes del pitch (27 de octubre)

0. **Decidido el 22/10: el remix de Lovable (saphen-ai.lovable.app) es el proyecto oficial.** El original se quedó sin créditos. Hoy, último día antes del congelamiento: poner las claves en el remix (cada una sale de su fuente), crear la cuenta, prompts 17 y 18, webhook de Twilio, **publicar** y grabar el clip con tiempos medidos. Pasos en `plan-lovable-pro-hasta-31-oct.md`. **Auditoría de la app publicada (22/10) con los 3 prompts de hoy y lo de después del pitch: `auditoria-remix-22-oct.md`.**

1. **Reactivar a Jennifer** (no responde desde junio): pedirle sus números (empresas, tarifa), un piloto con 3 de sus empresas configurado por ti y permiso para citarla. Las preguntas están en `entrevista-jennifer-notas.md`.
2. **Confirmar "10-15 empresas por consultor"**: sigue siendo un supuesto y es la pregunta más probable del jurado. Jahir tiene 7. Pregúntalo a Julieth y a Jennifer.
3. **Conversaciones por LinkedIn**, según `guia-linkedin-consultores.md`. El 19/10 respondieron 3 consultores: Jahir (llamada hecha el 20/10, veredicto rojo; pedirle 2 colegas técnicos o tecnólogos), Julieth (por agendar el jueves 22 o el viernes 23) y Astrid (noviembre). Karen, Henry, Camilo, Nydia y Mireya siguen pendientes, y faltan los enlaces de sus perfiles. Todo está en `seguimiento-consultores.md`.
4. **Pitch v2 listo en la plantilla institucional (6 slides), con el enlace ya cambiado a saphen-ai.lovable.app (22/10):** `pitch-santoto-emprende-2026-v2.pptx` y su PDF, con el guion en las notas del orador. Contenido y razones en `docs/pitch-v2-plantilla-6.md`. Ya no dice "10-15 empresas" ni "2 consultoras comprometieron pilotos". Falta: ajustar la frase de la propuesta de valor si la mejora Julián, confirmar con el coordinador el uso de la slide 5 para el mercado y pasarle el `verificador-cifras` antes de entregar. El pitch anterior (`pitch-santoto-emprende-2026.pptx`) queda solo como referencia.
5. **Mentorías** con el ingeniero de sistemas y con el coordinador, según `plan-5-dias-santoto.md`. **Hecha el 22/10:** "IA aplicada a los negocios" con Julián David Pareja Garzón. Notas y análisis en `mentoria-ia-22-oct.md`: diferenciarse de Gemini por personalización y precisión, medir tiempo por caso × casos, y vender con un video de un caso real. Preguntas para el profesor José Álvaro Rodríguez Botero (datos y gobierno de datos) en `preguntas-jose-alvaro.md`. Faltar a una es causal de descalificación. Las mentorías cierran el 23 de octubre.
6. **Grabar el clip de respaldo del WhatsApp**: primero renombra el contacto a "Saphen AI" y quita el voseo del prompt.
7. **Revisar el nombre en la portada:** dice "Andres", sin tilde. Tiene que coincidir con el formulario de inscripción (causal de descalificación si no coincide).

8. **Invitación al plan piloto del nuevo centro de emprendimiento de la universidad** (20/10), con Orlando Romero Rubio. Es aparte de Santoto Emprende: formulario de 10 minutos, una sesión de diagnóstico con él y luego unos 2 meses de acompañamiento con docentes, este año o el próximo. En el formulario, en "docente que acompaña", va su nombre. Formulario enviado el 20/10; falta agendar el diagnóstico, mejor después del 27. **Sigue sin respuesta la hora del pitch:** volver a preguntarla.

## Después del pitch (30 días)

Recortar el producto a los 3 trabajos, pasar a infraestructura real, conseguir el primer piloto pagado (aunque sea simbólico) y corregir el mensaje de la web, LinkedIn y el video. **Prueba del 30 de noviembre:** ¿hay al menos un consultor que se molestaría si SAPHEN desapareciera mañana?

## Qué hay en la carpeta

| Para… | Archivo |
|---|---|
| El pitch | `pitch-santoto-emprende-2026-v2.pptx` (versión para el 27/10) · `docs/pitch-v2-plantilla-6.md` · `plantilla-santoto/` (plantilla y cartilla oficiales) · `docs/verificacion-cifras-pitch.md` (fuentes y preguntas del jurado) · `docs/analisis-estrategico-integral.md` (guion de 2 minutos) · `docs/plan-5-dias-santoto.md` |
| Agentes de Claude Code | `.claude/agents/` (investigador de mercado SST, analista de entrevistas, verificador de cifras y revisor de producto SST). Se activan en una sesión nueva |
| Fortalecer el producto | `docs/preguntas-tecnicas.md` (30 preguntas técnicas, con las 8 que bloquean el piloto) · `docs/plan-lovable-pro-hasta-31-oct.md` (prompts 13 a 16 de corrección) |
| Imágenes | `imagenes/` (capturas del panel de admin del 21/10, slides del pitch v2 y referencias) |
| Hablar con consultores | `docs/seguimiento-consultores.md` (hoja de seguimiento) · `docs/entrevista-jennifer-transcripcion.md` (audio completo transcrito) · `docs/guia-linkedin-consultores.md` · `docs/entrevistas-consultores-sst.md` · `docs/plan-ejecucion-mom-test.md` · `docs/entrevista-jennifer-notas.md` |
| Vender | `docs/estrategia-anti-inercia.md` · `docs/mapa-competitivo-pg.md` |
| Validar el problema y la ruta de crecimiento | `docs/ax1-y-competencia-sst.md` (cómo se diferenció AX1 y la competencia SST verificada) · `docs/analisis-entrevista-jahir.md` (entrevista del 20/10) · `docs/validacion-problema-cumplimiento.md` (veredicto: vitamina por ahora) · `docs/analisis-ax1-contabilidad-vs-sst.md` (por qué no empezar por contabilidad) · `docs/guion-jahir-20-oct.md` |
| Producto y stack | `docs/estado-producto-pg.md` · `docs/inversion-stack-piloto.md` · `docs/evaluacion-stack-rivales-fundraising.md` |
| Mercado y referentes | `docs/informe-saphen.md` (normativa y cifras con fuente) · `docs/benchmark-startups-global.md` · `docs/deck-saphen.md` |

## Lo que no pasa a la otra cuenta

El historial de estas conversaciones, los conectores de claude.ai y las skills que vienen de la cuenta. Las herramientas locales sí siguen: SkillSpector está en `C:\Users\us\.local\bin\skillspector.exe` (para usarlo como comando, corre una vez `python -m uv tool update-shell`).
