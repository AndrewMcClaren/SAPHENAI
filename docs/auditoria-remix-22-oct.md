# Auditoría de la app publicada (saphen-ai.lovable.app) — 22 de octubre de 2026

**Quién la hizo:** el agente `revisor-producto-sst`, el 22/10 a las 21:30 (hora de Bogotá), con las skills webapp-testing, diagnosing-bugs y security-audit.
**Cómo:** solo lectura. Sin iniciar sesión, sin enviar formularios, sin POST y sin mensajes al webhook. Las pantallas internas se revisaron leyendo el JavaScript público.
**Veredicto:** **sirve para el pitch si hoy se arreglan los botones de la portada y la vista previa, y si el demo se hace desde el panel de admin con un guion controlado. No está lista para un piloto con datos reales.**

## Lo que cumple

- /admin sin sesión manda a /login; un usuario sin permisos ve "Acceso restringido".
- En el JavaScript público no hay claves sensibles: solo la clave pública de Supabase, que es normal.
- La portada no tiene voseo, cifras infladas, "sin consultores externos" ni Kaizen. El hero y los 4 pasos coinciden con el pitch.
- Una obligación con fecha pasada ya sale como "Vencida" en /admin y en el PDF.
- El onboarding pide autorización con enlace a /privacidad antes de vincular el WhatsApp (no menciona de forma explícita los datos sensibles).
- La portada no da errores, carga en unos 2,3 s y no se desborda en el celular.

## Para HOY (antes del congelamiento), agrupado en 3 prompts

Son cambios de texto y destinos de botones, de bajo riesgo. Se agrupan para gastar menos créditos.

### Prompt H1 — Portada, vista previa y archivos del sitio

> En la página de inicio, sin cambiar diseño ni colores:
> 1. El botón "Solicitar demo" debe abrir https://wa.me/57[TU NÚMERO]?text=Hola%2C%20quiero%20ver%20el%20demo%20de%20SAPHEN en una pestaña nueva. Oculta el botón "Probar el demo por WhatsApp" (no lo borres del código).
> 2. Oculta la rejilla de íconos (Asistente, Procesos, Riesgos, Indicadores, IA, Hallazgos, Marca, Captura, Simulación, Automatización) que está debajo de "Cómo funciona". No la borres del código.
> 3. Etiquetas del head: title, og:title y twitter:title = "SAPHEN AI — Cumplimiento normativo automatizado con IA"; description, og:description y twitter:description = "El SG-SST de todas tus empresas, por WhatsApp. Hecho para consultores que atienden varias micropymes."; og:image y twitter:image = https://saphen-ai.lovable.app/saphen-og.png; agrega og:url = https://saphen-ai.lovable.app/; elimina twitter:site; pon <html lang="es">.
> 4. En site.webmanifest cambia la descripción por la misma frase de la descripción. En robots.txt y sitemap.xml cambia saphenai.lovable.app por saphen-ai.lovable.app.
> No cambies ningún otro texto visible.

*Por qué:* hoy "Solicitar demo" va a /login y "Probar el demo" redirige a /login; un jurado que abra el enlace de las slides termina en una pantalla de ingreso. La vista previa al compartir el enlace dice "Manufactura, Logística, Agro, Minería", y el idioma de la página está marcado como inglés.

**Antes de pegarlo:** pon tu número de WhatsApp. Si prefieres que la demo se pida por correo o con un formulario, cámbialo en el punto 1.

### Prompt H2 — Login, onboarding, privacidad y 404

> Cambia solo textos y enlaces, sin tocar el diseño ni la lógica:
> 1. En /login: el párrafo de bienvenida por "Ingresa para ver el SG-SST de tus empresas."; la etiqueta "Id Corporativo" por "Correo"; elimina la fila "Cifrado extremo · Cumplimiento DIAN · ISO 27001"; el enlace "Privacidad" debe llevar a /privacidad, y oculta "Soporte", "Seguridad" y "Términos".
> 2. En /onboarding, el botón "Demo rápido" debe crear la empresa "Ferretería El Tornillo S.A.S. (demo)" en lugar de "Universidad Demo SAS".
> 3. En /privacidad, cambia el correo "privacidad@saphenai.com" por "[TU CORREO REAL]" en todas las partes donde aparece.
> 4. Traduce la página 404: "Página no encontrada", "La página que buscas no existe o se movió." y el botón "Volver al inicio".

*Por qué:*
- **ISO 27001 es una certificación que SAPHEN no tiene**, y la DIAN no tiene nada que ver con SST. Si un jurado pregunta por el certificado, el pitch queda sin piso.
- **"Universidad Demo SAS"** la crea cualquier cuenta nueva, y los jurados son de la universidad.
- **El dominio saphenai.com no existe** (no tiene registros de correo). El único canal para reclamos de la Ley 1581 hoy no recibe nada, y cualquiera podría registrar el dominio y quedarse con las solicitudes.

### Prompt H3 — Panel de admin en español (es desde donde vas a hacer el demo)

> En el panel de administración, sin cambiar la lógica ni el diseño:
> 1. En /admin: el título "Panel de tenants" por "Empresas"; elimina el subtítulo "Todas las empresas registradas. Bypass de RLS · service role server-side."; renombra la columna "Compliance" a "Cumplimiento"; oculta la columna "Multa potencial" sin borrar su cálculo.
> 2. En /admin/$companyId, pestaña SGSST, y en el PDF de la carpeta: Estado en español (pending = Pendiente, completed o done = Cumplida, overdue = Vencida); Recurrencia (monthly = Mensual, quarterly = Trimestral, semiannual = Semestral, annual = Anual); Tipo con nombre legible en lugar del interno (por ejemplo "inspecciones_seguridad" = "Inspección de seguridad"); fechas como "15 oct 2026".

*Por qué:* como tu correo está en `ADMIN_EMAILS`, la app te manda a /admin, y ahí se ven textos técnicos y en inglés. La multa no está validada: para una microempresa el tope es de 5 SMMLV ($8.754.525 en 2026, Decreto 472 de 2015).

## Para después del pitch (28 al 31 de octubre)

| # | Gravedad | Qué | Prompt |
|---|---|---|---|
| B2 | **Bloquea el piloto** | La ficha de cada empresa (SGSST, pendientes, carpeta PDF) solo existe para el superadmin. Un consultor normal no ve la evidencia ni puede sacar la carpeta. "Mis empresas" no está en el menú. La evidencia no aparece ligada a cada obligación | "Lleva al panel del consultor (no admin) la ficha de cada empresa que hoy solo existe en /admin/$companyId: pestaña SGSST, 'Pendientes del consultor' y el botón 'Descargar carpeta para inspección'. Al hacer clic en una empresa en /mis-empresas debe abrirse esa ficha, solo para las empresas asignadas a ese consultor. Agrega 'Mis empresas' al menú principal. No cambies el panel de admin, el diseño ni la lógica de permisos existente." |
| G6 | Grave | El formulario de empresa pide "Régimen tributario" y no pide número de trabajadores ni clase de riesgo ARL, que son los datos que usa la Resolución 0312 | "En el formulario de crear empresa (y en el onboarding), reemplaza el campo obligatorio 'Régimen tributario' por dos campos obligatorios: 'Número de trabajadores' (número) y 'Clase de riesgo ARL' (I, II, III, IV, V), y guárdalos en employee_count y arl_risk_level. Deja 'Tamaño' como opcional. No cambies todavía la lógica que crea las obligaciones." Después, el prompt 14 |
| G7 | Grave (con el consultorio jurídico) | A /privacidad le faltan razón social, NIT o cédula, domicilio y teléfono; no dice que los datos pasan a Twilio, Google, Supabase, Lovable y Cloudflare (fuera del país); muestra "BORRADOR"; dice "BAJA" pero el panel dice "STOP"; menciona cápsulas que no existen | "En /privacidad, en la sección '1. Responsable del tratamiento', agrega razón social, NIT o cédula, domicilio, dirección y teléfono: [datos]. Agrega una sección 'Encargados y transferencia internacional' que diga que los datos se alojan y procesan con Supabase, Cloudflare, Twilio y Google (Gemini), con servidores fuera de Colombia, y para qué se usa cada uno. Quita la etiqueta 'BORRADOR'. No cambies las demás secciones." Revisar también quién es responsable y quién encargado de los datos de salud |
| G8 | Grave si se muestra | Dentro de la app sigue el producto viejo: sugerencias del copiloto sobre prestaciones, UVT y régimen simple; agentes "Jurídico" y "Contador"; "Control Room", "DMN", "Cartógrafo"; menú con Captura, Diccionario y Simulación | "En /copiloto cambia solo las 4 preguntas sugeridas por: '¿Qué estándares mínimos aplican a una empresa de 8 trabajadores riesgo II?', '¿Cada cuánto debe reunirse el comité de convivencia laboral?', '¿Qué evidencia pide el Ministerio para la capacitación anual?', '¿Cuándo vence la autoevaluación de estándares mínimos?'. No cambies el diseño ni la lógica del copiloto." |
| M3 | Menor | Letra de 9 y 10 px en la portada y enlace de privacidad con área táctil de 15 px en celular | "En la página de inicio sube a mínimo 12 px la frase 'Hecho para consultores que atienden varias micropymes' y los textos del pie, y dale al enlace de la política un área táctil de al menos 24 px de alto. No cambies colores ni textos." |
| M5 | Menor (endurecimiento) | Faltan cabeceras que eviten que /login se meta dentro de otra página | "Agrega en el servidor las cabeceras X-Frame-Options: DENY (o CSP frame-ancestors 'none') y Permissions-Policy: camera=(), microphone=(), geolocation=() en todas las rutas. No cambies nada más." |
| M6 | Informativo | GET al webhook devuelve 200 con una página vacía; lo correcto sería 405 | Sin prompt por ahora |

## Lo que tienes que comprobar tú con tu cuenta

1. **Al entrar:** si te manda directo a /admin, eres superadmin y no vas a ver "Mis empresas". El demo se hace desde /admin.
2. **/mis-empresas** (escribe la URL; no está en el menú): que aparezca "Ferretería El Tornillo S.A.S." con puntaje, vencimientos a 15 días y última evidencia.
3. **La carpeta PDF** desde /admin/[empresa]: que diga 8 trabajadores, riesgo II, Vigía SST y 7 estándares, y que cada evidencia tenga archivo, fecha, hora y quién la envió.
4. **Pendientes del consultor:** que la pregunta que la IA no supo responder aparezca con la empresa y la fecha.
5. **Mañana en la mañana:** que las obligaciones con fecha pasada sigan en "Vencida" y que las recurrentes tengan la siguiente creada.
6. **WhatsApp desde tu celular:** manda una foto; debe responder rápido, en tuteo, y la foto debe aparecer una sola vez. Escribe "BAJA" y mira si te da de baja.
7. **Pregúntale a Lovable, sin cambiar nada:** "¿Las funciones de /whatsapp-test (enviar un WhatsApp a cualquier número), /whatsapp-monitor y las de /admin revisan en el servidor que el usuario sea superadmin? ¿Un usuario recién registrado puede ver mensajes o empresas de otros? ¿Qué proveedor de IA responde hoy y si la clave gratuita de Gemini sigue como respaldo?"
8. **Una cuenta nueva de prueba:** que no vea empresas ajenas y que el "Demo rápido" ya no cree "Universidad Demo SAS".
