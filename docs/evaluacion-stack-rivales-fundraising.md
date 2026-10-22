# Stack técnico, rivales en Santoto Emprende y post de fundraising

**Fecha:** 17 octubre 2026 · **Pitch:** 27 octubre (10 días)

## Resumen

1. **El stack sirve para Ideación y para el pitch. No reconstruyas nada antes del 27.** Un prototipo funcional casi sin costo es un argumento a tu favor (eficiencia de capital), no algo que esconder.
2. **Hay un riesgo que sí bloquea el primer piloto pagado: los datos personales.** En el nivel gratuito de la API de Gemini, Google puede usar lo que le envías para mejorar sus productos, y puede haber revisores humanos. El SG-SST maneja datos de salud de trabajadores, que son datos sensibles bajo la Ley 1581 de 2012. Un producto de cumplimiento normativo no puede incumplir el habeas data.
3. **De los 22 proyectos restantes, ninguno es claramente mejor negocio que SAPHEN.** Algunos sí son más fuertes en criterios puntuales del jurado: FINEX y TRIAH son tu competencia real en Bogotá.
4. **La descripción pública de SAPHEN en la web del concurso sigue con el posicionamiento viejo** ("Plataforma Agéntica... cuatro agentes de IA"). Jurados y votantes la están leyendo.
5. **El post de Colombia Tech es genérico pero sirve de checklist.** Lo que más le falta a SAPHEN según esos tips: tracción pagada (aunque sea simbólica), un "por qué tú" creíble y un data room básico.

---

## 1. El stack: Lovable + Gemini gratis + Twilio gratis

### Qué es cada pieza en realidad

| Pieza | Qué es | Para el pitch (27 oct) | Para un piloto pagado con datos reales |
|---|---|---|---|
| **Lovable** | Genera una app React sobre **Supabase** (Postgres, autenticación, funciones). Supabase es infraestructura real: aguanta cientos de empresas sin problema. | Suficiente | Suficiente, con una condición: el código tiene que ser tuyo (conectar Lovable con GitHub). |
| **Gemini API gratis** | Nivel gratuito con límites de solicitudes por minuto y por día. Google puede usar las entradas y salidas para mejorar sus productos, con posible revisión humana, y pide no enviar información personal o sensible. | Suficiente con datos de demo | **Bloqueante.** Pasar al nivel pago (o Vertex AI) antes de cargar datos de trabajadores. |
| **Twilio gratis** | Sandbox de WhatsApp: número compartido de Twilio, cada usuario debe enviar un código "join" para activarlo y la inscripción vence. | Suficiente para demo | **Bloqueante.** Contradice tu promesa de "cero fricción para el operario". |

### Por qué Twilio sandbox no llega a producción

Tus alertas de vencimiento son mensajes que inicia la empresa, no respuestas del usuario. En WhatsApp Business eso exige:
- Número propio verificado (verificación de negocio en Meta).
- Plantillas de mensaje aprobadas por Meta para escribir fuera de la ventana de 24 horas.
- Cobro por cada plantilla enviada (Meta, más la tarifa de Twilio si sigues con Twilio; Meta Cloud API directa es la alternativa sin intermediario).

La verificación y aprobación de plantillas toma días o semanas. Arráncala antes de prometerle fecha de piloto a un consultor.

### Evidencia de que el riesgo es real

En la carpeta del proyecto hay un video llamado *"subidad documentos, toca cortar pq agente juridico no respondio"*. El demo ya falló una vez. Con límites de nivel gratuito, puede volver a pasar frente al jurado.

### Plan por fases

| Cuándo | Qué hacer | Costo aproximado |
|---|---|---|
| **Antes del 27 oct** | 1) Video grabado del demo como respaldo; no depender del demo en vivo. 2) Conectar Lovable con GitHub (código propio, sirve para el data room). | $0 |
| **Antes del primer piloto con datos reales** | Gemini en nivel pago o Vertex AI. Número de WhatsApp Business propio y plantillas de utilidad aprobadas. Política de tratamiento de datos y autorización expresa de los trabajadores (Ley 1581). Plan pago de Supabase con copias de seguridad. | Bajo: Supabase Pro ~US$25/mes; Gemini y WhatsApp cobran por uso y a volumen de piloto son pocos dólares |
| **Con 5+ consultores pagando** | Evaluar salir del editor de Lovable a un flujo de desarrollo propio; logs, monitoreo y alertas de caídas. | Tiempo, no dinero |

### Cómo contarlo en el pitch

- **No digas** "Twilio gratis" ni "Gemini gratis".
- **Sí di:** "Construí un prototipo funcional sobre WhatsApp con costo casi cero. El capital semilla va a pasarlo a producción: número de WhatsApp verificado e IA con protección de datos de los trabajadores."
- Eso responde la pregunta típica del jurado ("¿en qué usarías el premio?") y convierte la debilidad en eficiencia.

### Corrección aplicada en la slide 4

La slide 4 decía "318 tests pasando en producción". Con el sistema sobre el sandbox de Twilio, "en producción" era exagerado y un jurado técnico lo podía detectar. Ya dice **"318 pruebas automatizadas pasando"** (17 oct).

---

## 2. Rivales en Santoto Emprende 2026 (Etapa Ideación)

### Contexto que importa

- **23 proyectos** en Ideación. Se premia **1 por sede**. SAPHEN compite en **Bogotá contra 7**.
- **El ganador de cada sede es el de mayor puntaje en el pitch** (TDR, sección 11). El 70/20/10 (expertos, bootcamp, votaciones) era la ponderación de la fase 1, que ya pasó.
- El pitch del 27 de octubre es **virtual ante jurados** (TDR, cronograma).
- Fuente: descripciones públicas en santotoemprende.usta.edu.co. Las presentaciones en PDF de Bogotá no se pudieron leer (el sitio fuerza descarga), así que la evaluación es sobre las descripciones.

### Los 7 rivales directos (Bogotá)

| Proyecto | Qué hace | Fortaleza ante el jurado | Debilidad como negocio | Amenaza para SAPHEN |
|---|---|---|---|---|
| **FINEX** | Educación financiera para grados 9-11, licencias a colegios | Comprador claro (colegio), ODS 4 evidente, se entiende en 10 segundos | Colegios compran lento y con poco presupuesto | **Alta** |
| **TRIAH** | "CFO digital" con IA para familias y pymes | Mismo carril que SAPHEN ("IA para pymes"), suena ambicioso | Dos mercados a la vez (familias y empresas), uso opcional, categoría llena de apps | **Alta**: si el jurado los ve parecidos, se dividen el voto "tech" |
| **Agro Connect** | Marketplace productor-consumidor sin intermediarios | ODS fuertes (hambre cero, trabajo decente), narrativa emotiva | Idea muy repetida; los marketplaces agro fallan por logística y cadena de frío | Media |
| **CIVIL IA** | Plataforma de información técnica y económica de construcción | B2B, sector grande | Propuesta vaga; ya hay jugadores de información de precios de construcción | Baja-media |
| **Protecka (PCK)** | Ropa deportiva y de protección para motociclistas | Producto tangible, mercado moto grande en Colombia | Marca de consumo, poca diferenciación, escala limitada | Baja |
| **TODO POR COLOMBIA** | Problemáticas sociales del territorio (sin producto definido en la descripción) | Discurso de impacto | No se entiende qué vende ni a quién | Baja |
| **TEJESSI** | Piezas tejidas a crochet personalizadas | Historia emocional, producto visible | Negocio artesanal, no escala | Baja |

**Cómo ganarle a FINEX y TRIAH:**
- Frente a TRIAH: **SAPHEN resuelve una obligación legal con multa, TRIAH un deseo opcional.** Dilo explícitamente: "No es una app que la pyme quiera usar; es una obligación que la ley le impone desde el primer trabajador."
- Frente a FINEX: igualar su claridad. Tu primera frase debe decir quién paga, en una línea: "El consultor SST paga $350.000 al mes para manejar el triple de empresas."

### Los otros 15 (otras sedes, no compiten contigo por el premio)

| Proyecto | Sede | Lectura rápida |
|---|---|---|
| **Veridika** | Villavicencio | LegalTech: certifica que un documento existía en una fecha y no fue alterado, usando un hash sin guardar el contenido. Técnicamente sólido y barato de operar. Límite: en Colombia la presunción legal del estampado cronológico la dan entidades de certificación acreditadas (Ley 527 de 1999). |
| **WasteNova** | Villavicencio | Convierte biomasa residual de la agroindustria en bioinsumos y biopolímeros (consultoría + maquila). B2B con industria regional real. Depende de la capacidad técnica del equipo y requiere capital. |
| **NovaPiedra** | Tunja | Muebles y decoración en terrazo hecho con escombros de construcción. Tangible, economía circular, prototipo físico fácil de mostrar. |
| **PRUVIA** | Bucaramanga | Capacitación B2B en IA que mide productividad con evidencia real. Buen momento de mercado, categoría concurrida. |
| **EGInnova** | Bucaramanga | "Plataforma con IA para automatizar procesos de MiPymes". Es la versión genérica del pitch viejo de SAPHEN. |
| **App Pesca Artesanal** | Villavicencio | Marketplace pescador-consumidor. Fuerte en lo social, difícil en logística y cadena de frío. |
| **Segunda Mirada** | Bucaramanga | Recicla empaques de lentes de contacto de la clínica de la universidad en filamento 3D. Muy bien para un jurado de la universidad, mercado pequeño. |
| **EcoSantander** | Bucaramanga | Plástico reciclado a madera plástica. Modelo conocido, intensivo en capital. |
| **Alaska Paws** | Bucaramanga | Autolavado de mascotas. Negocio local rentable, no escalable como startup. |
| **CiberAngels** | Tunja | Educación en ciberseguridad + medio ambiente. Mezcla dos temas sin foco. |
| **Flag Football Búfalo Bills** | Tunja | Ecosistema de flag football en Boyacá. Comunidad local. |
| **Feria Arte Circuito** | Villavicencio | Red de circulación de arte independiente. Cultural, monetización incierta. |
| **Kamellia, ATHRO, Moonflower** | Tunja / Villavicencio | Marcas de consumo (joyería personalizada, ropa deportiva, sublimación e impresión 3D). Poca barrera de entrada. |

### La lista que pediste: ¿hay proyectos mejores que SAPHEN?

**Como negocio escalable con ingreso recurrente, no.** Ninguno de los 22 combina obligación legal, mercado definido, ingreso mensual y canal de distribución como SAPHEN. Dicho eso, estos son mejores que SAPHEN **en algo concreto**, y de cada uno hay algo que aprender:

| # | Proyecto | En qué es mejor que SAPHEN | Qué tomar |
|---|---|---|---|
| 1 | **FINEX** | Claridad: comprador, usuario e impacto en una frase | Abrir el pitch con quién paga y cuánto |
| 2 | **Veridika** | Diferenciador técnico simple y verificable | Calcular un hash de cada evidencia que genera SAPHEN y guardarlo con fecha. Es tu diferenciador "historial inmutable" del análisis anterior, y es barato de construir |
| 3 | **NovaPiedra** | Prototipo tangible y fácil de mostrar | Como el pitch es virtual: tener listo un clip de 10-15 segundos del WhatsApp real (grabación de pantalla) para compartir si el jurado pregunta, no solo diapositivas |
| 4 | **WasteNova** | Encaje con una industria regional concreta | Nombrar ciudades y consultores concretos, no "Colombia" en abstracto |
| 5 | **TRIAH** | Ambición de visión (un "CFO" completo) | Tu visión de "cerebro operativo" cumple ese papel; no la quites del cierre |
| 6 | **PRUVIA** | Promesa medible con evidencia | Tu ROI 7:1 cumple ese papel; mantenlo en números |

### Acciones para el concurso

1. **Votaciones**: ~~es el puntaje más barato~~ corrección del 17/10: los votos pesaban solo en la fase 1; el ganador sale del puntaje del pitch. Pedir votos ya no mueve el resultado final.
2. **Descripción pública desactualizada**: pide a los organizadores que reemplacen el texto de "Plataforma Agéntica... cuatro agentes" por el posicionamiento consultor-first. Propuesta de texto: *"SAPHEN AI es el empleado digital del consultor SST independiente: automatiza la evidencia, las alertas y la documentación de todas sus empresas por WhatsApp, para que pase de manejar 15 a 45 empresas sin contratar a nadie."*
3. **Bootcamp (20%)**: asistencia completa a las mentorías que quedan; es puntaje casi asegurado.

---

## 3. El post de Colombia Tech: tips para levantar capital

**Qué dice (resumen de las 9 láminas):** la narrativa pesa más que el product-market fit (por qué tú, por qué ahora); el deck trata del mercado y tu ventaja injusta, no del producto; los inversionistas compran tracción, no sueños; levantar toma de 3 a 6 meses y hay que empezar antes de necesitarlo; no todo cheque vale igual (busca red, experiencia o mercado); el data room debe estar listo antes de la primera reunión seria; te van a decir que no muchas veces. Cierra con "comenta CAPITAL" para recibir una guía: es un imán de leads, sin datos ni fuentes.

### Aplicado a SAPHEN

| Tip | Estado de SAPHEN | Acción |
|---|---|---|
| **Por qué tú, por qué ahora** | "Por qué ahora" está bien cubierto (Res. 0312, WhatsApp, IA). "Por qué tú" es débil: estudiante de Ingeniería de Datos con experiencia en modelado de procesos. | Construir el "por qué tú" con hechos: las conversaciones con las 2 consultoras y lo que aprendiste. Solo di "he trabajado con consultores SST" si es literal. |
| **Mercado y ventaja injusta** | El mercado está claro ($84.000M/año). La ventaja injusta hoy no existe: el canal consultor y WhatsApp se pueden copiar. | Candidatas a construir: exclusividad con las primeras consultoras, alianza con una ARL, base normativa verificada, y a futuro los datos acumulados. |
| **Tracción, no promesas** | "2 consultoras comprometieron pilotos" es intención, no tracción. | Convertir al menos una a piloto pagado, aunque sea con precio simbólico, antes del 27. "1 consultora pagando" pesa más que "2 interesadas". |
| **Empezar antes de necesitarlo** | El premio son $900.000 COP: simbólico. | Empezar ya a mapear fuentes de capital semilla no reembolsable (Fondo Emprender del SENA, convocatorias de iNNpulsa) y ángeles. |
| **No todo cheque vale igual** | Sin inversionistas todavía. | Priorizar gente con red en SST: ejecutivos de ARL, el Consejo Colombiano de Seguridad, consultoras grandes. |
| **Data room listo** | No existe. | Ver lista abajo. |
| **Inmunidad al rechazo** | Fase de ventas con consultores que arranca. | Registrar cada "no" con su razón; es el mismo material que alimenta las entrevistas Mom Test. |

### Data room mínimo para SAPHEN

- Constitución de la empresa (SAS) y composición accionaria.
- Propiedad del código: repositorio en GitHub a nombre de la empresa (ver sección 1).
- Notas de las entrevistas Mom Test y cartas de intención de las consultoras.
- Unit economics y supuestos de precio (ya están en el deck).
- Arquitectura técnica de una página, con el plan de paso a producción y la política de tratamiento de datos. **Aquí es donde un inversionista va a preguntar por Gemini gratis y el sandbox de Twilio**: en Ideación no importa, en una ronda seed sí.
