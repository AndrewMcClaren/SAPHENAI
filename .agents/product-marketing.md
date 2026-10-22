# Product Marketing Context: SAPHEN AI

**Document version:** 2.2
**Fuentes:** deck (saphenai-deck.lovable.app, 11 diapositivas), web oficial (saphenai.lovable.app), `informe.pdf` (investigación de mercado y marco normativo SG-SST, sept. 2026), `saphen_content_master_30.md` (plan de 30 carruseles), capturas de WhatsApp del bot, análisis competitivo oct. 2026, investigación de mercado de consultores SST oct. 2026.

**Changelog**
- 2.2: corrección de datos de AX1 y competencia SST verificada (21/10/2026). AX1 no tiene "~$8 mil millones" en ventas: proyecta ~$3.000 millones para 2026, con ~3.000 clientes y 15 empleados, sin inversión. Vende a contadores **y** a empresas, desde $99.000/mes. Su fundador es un emprendedor serial, así que el caso no es comparable en velocidad. Se suma la evidencia de 2 entrevistas (Jennifer: vitamina; Jahir: no pagaría porque usa Gemini). Detalle en `docs/ax1-y-competencia-sst.md` y `docs/analisis-entrevista-jahir.md`.
- 2.1: corrección de cifras (17/10/2026). Portafolio del consultor unificado en 10-15 empresas; mercado de ~10.000 consultores anclado a las 171.571 licencias SST de MinSalud (se descarta la triangulación anterior, que era aritméticamente incorrecta); multas separadas entre incumplimiento y accidente mortal. Detalle en `docs/verificacion-cifras-pitch.md`.
- 2.0: pivote a modelo consultor-first. Se añade Cerebro Operativo (Company Brain), pricing por portafolio, análisis competitivo actualizado con AX1/Dapta, landscape de nómina como océano rojo, y distribución vía consultores SST. Se redefine al consultor como cliente primario y a la pyme como usuario final.
- 1.2: posicionamiento principal definido: cumplimiento SST, impuestos y nómina por WhatsApp. La mejora de procesos queda como secundaria.
- 1.1: se revisaron los 8 videos de demo y se confirmó la web completa. Se agregó el recorrido real del producto.
- 1.0: primer borrador a partir de deck, web, investigación normativa, plan de contenido y capturas.

---

## 1. Product Overview

- **Nombre:** SAPHEN AI (SaphenAI).
- **Descripción en una línea:** Plataforma que le permite al consultor SST manejar 3x más empresas automatizando cumplimiento, evidencia y documentación por WhatsApp.
- **Descripción alternativa (para la pyme):** Cumplimiento SST, impuestos y nómina por WhatsApp — tu empresa protegida sin instalar nada.
- **Categoría YC:** Fusión de categoría 02 (AI-native service company) con categoría 04 (Company Brain) — servicio de cumplimiento + mapa operativo vivo.
- **Qué hace:** Cuatro agentes de IA especializados (SST, tributario/DIAN, laboral/nómina, contable) trabajan en segundo plano. El empleado solo envía un mensaje o una foto por WhatsApp; la IA extrae los datos, valida la evidencia, detecta vencimientos y genera alertas y soportes firmados.
- **Módulos en la web:** Asistente, Procesos, Riesgos, Indicadores, IA, Hallazgos, Marca, Captura, Simulación y Automatización.
- **Fase:** pre-venta / pilotos. Objetivo: validar modelo consultor-first con 7-10 entrevistas Mom Test y cerrar 3-5 consultores piloto en 90 días.

### Arquitectura de dos capas (Cerebro Operativo)

**Capa 1 — Cumplimiento (el gancho):**
SST (SG-SST, Resolución 0312), DIAN/tributario (facturación, retenciones, UVT), laboral/nómina (prestaciones, seguridad social, contratos). Es lo que obliga a la pyme a cumplir y lo que el consultor necesita documentar cada mes.

**Capa 2 — Cerebro Operativo (el candado):**
Cuentas por pagar, compras, contratos, relaciones con proveedores. Un grafo vivo de la empresa con 4 tipos de nodos: Procesos, Personas, Obligaciones y Evidencia. Cada interacción por WhatsApp alimenta el grafo, creando un mapa operativo que el consultor y el dueño consultan. Mientras más datos tiene, más valor entrega y más difícil es irse.

**Referentes internacionales:** Rippling (sistema operativo de empresa), Clara/Jeeves (compliance financiero LATAM), Zapier (automatización como plataforma). SAPHEN combina compliance local + automatización operativa en un canal que el micropyme ya usa.

### Modelo de recurrencia: por qué pagan mes a mes

**Narrativa central:** SAPHEN no es un software que la empresa llena de datos los fines de semana. Es un empleado digital 24/7. Si el consultor cancela, el "empleado" se apaga: los vencimientos se pierden, la evidencia deja de generarse, y el riesgo de multas regresa.

**Pilares de recurrencia (roadmap de 18 meses):**

| Pilar | Qué hace | Por qué es recurrente | Fase |
|---|---|---|---|
| **Alertas y evidencia continua** | Alertas de vencimiento, generación de evidencia firmada, score de cumplimiento | Sin el monitoreo, la empresa vuelve a ser vulnerable | Fase 1 (ahora) |
| **Dashboard centralizado** | Vista consolidada de todas las empresas del consultor, historial acumulado | El historial de evidencia es el lock-in real: si se va, pierde meses de documentación | Fase 1 (ahora) |
| **Monitoreo regulatorio** | Escaneo de cambios en DIAN, UGPP, Resoluciones SST, alertas tributarias | Mantener los puentes de datos actualizados frente a cambios legales requiere actualización constante | Fase 2 (mes 6+) |
| **Conectores operativos** | Integración con Siigo/Alegra, bancos, correo corporativo | Una vez conectado, desconectar es doloroso y arriesga la continuidad operativa | Fase 3 (mes 12+) |

**Principio PG:** "Si puedes conseguir que 5 consultores te paguen $500K al mes usando tu producto a medias y tú como humano a medias, tienes un negocio. Si no puedes, ningún conector vivo te va a salvar." Construir solo lo mínimo que genera lock-in antes de validar la demanda.

### Producto tal como funciona (verificado en las demos)
- **Onboarding en 3 pasos:** (1) vincular WhatsApp: la app genera un código tipo "VINCULAR xxxx" que el usuario envía al bot; (2) datos de la empresa (razón social, NIT, sector, ciudad, tamaño, todo opcional); (3) ajustar agentes con instrucciones personalizadas.
- **Agentes activos en la app:** Jurídico (contratos, derecho corporativo y laboral), Contador (impuestos, NIIF y obligaciones DIAN), Cumplimiento (regulaciones sectoriales y reportes) y Vigía SGSST (seguridad y salud en el trabajo).
- **Control Room:** panel con "Score de cumplimiento" (0 a 100), "Lo que pasó hoy", "Próximas obligaciones" con días restantes, "Procesados recientemente" y "Contactos que se dieron de baja".
- **Copiloto Legal y Contable:** chat de consulta sobre derecho colombiano con RAG. Cita fuentes como el Diario Oficial.
- **Análisis Documental Inteligente:** sube contratos, facturas o certificados. La IA extrae datos, detecta riesgos y guarda el resultado en el expediente.
- **WhatsApp del bot:** alertas de vencimientos, resumen de obligaciones pendientes, cifras de referencia (UVT 2026: $52.374), respuestas con enlaces y fechas según el último dígito del NIT.

---

## 2. Modelo de distribución: consultor-first

### Por qué vender al consultor, no a la pyme

| Factor | Directo a pyme | Vía consultor SST |
|---|---|---|
| CAC estimado | $200K-$400K COP | $50K-$120K COP |
| Ciclo de venta | 2-4 semanas (dueño desconfiado) | 1 semana (profesional que entiende el problema) |
| Empresas por venta | 1 | 15-30 (el portafolio del consultor) |
| Churn risk | Alto (pyme se olvida, no ve valor) | Bajo (consultor lo usa como herramienta de trabajo) |
| Soporte | Alto (pyme no entiende la norma) | Bajo (consultor sabe la norma, solo necesita la herramienta) |
| Upsell | Difícil | Natural (más módulos = más servicios que vender) |

**Modelo inspirado en AX1 (Miguel Mc Allister):** AX1 automatiza la contabilidad con IA para contadores y empresas, desde $99.000 al mes, conectándose primero a Siigo. Tiene ~3.000 clientes, 15 empleados y una proyección de ~$3.000 millones en ventas para 2026, sin inversión (Portafolio, 1/10/2026). SAPHEN toma su método (herramienta del profesional, no su reemplazo; entrar encima de lo que ya usan; onboarding a mano) aplicado a consultores SST. Detalle en `docs/ax1-y-competencia-sst.md`.

### El consultor como usuario principal

El consultor SST independiente es el cliente primario. La pyme es el usuario final (sus empleados reportan por WhatsApp), pero la decisión de compra, onboarding y retención dependen del consultor.

**Propuesta de valor para el consultor:**
1. Triplicar su portafolio sin contratar asistentes.
2. Automatizar la documentación mensual que más tiempo le consume.
3. Tener un dashboard centralizado de todas sus empresas.
4. Generar evidencia auditable sin visitar cada empresa.
5. Diferenciarse de otros consultores con tecnología.

**Propuesta de valor para la pyme (comunicada por el consultor):**
1. Cumplimiento continuo, no solo cuando el consultor visita.
2. Todo por WhatsApp, sin instalar nada.
3. Evidencia firmada y lista para inspección.
4. Menor costo que un coordinador SST de planta.

---

## 3. Target Audience

### Cliente primario: consultor SST independiente

- **Perfil:** profesional en SST, salud ocupacional o afines. 3-15 años de experiencia. Trabaja independiente o con 1-2 asistentes.
- **Portafolio:** maneja 10-15 empresas (estimado; pendiente de validar en entrevistas Mom Test). Es la cifra que usa el pitch.
- **Tamaño de sus clientes:** micropymes de 2-50 trabajadores, riesgo I-III.
- **Ingreso mensual por empresa:** $250K-$680K COP por mantenimiento del SG-SST.
- **Ingreso mensual total estimado:** $3M-$10M COP.
- **Ciudades:** Bogotá, Medellín, Bucaramanga, Barranquilla, Cali.
- **Mercado:** ~10.000 consultores SST independientes en Colombia (estimación conservadora). Ancla verificable: 171.571 licencias SST expedidas entre 2013 y junio de 2022 (MinSalud, vía Safetya). La triangulación anterior (1,5M × 42% ÷ 15) daba 42.000, no 10.000, y usaba mal el 42% (es el cumplimiento promedio de estándares, no el % de empresas que cumplen); se descartó. SAM realista: 3.000-4.000 en las 5 ciudades principales.
- **Cómo lo encuentras:** LinkedIn, grupos de WhatsApp/Facebook de SST, eventos de seguridad y salud en el trabajo, directorios de ARL, referidos de las 2 consultoras que ya validaron el producto.

### Usuario final: la micropyme

- **Tipo:** micro y pequeñas empresas colombianas, 2-50 trabajadores, riesgo I-III.
- **Sectores:** manufactura, logística, agro, servicios, comercio.
- **Decisor:** dueño o gerente (pero la recomendación viene del consultor).
- **Caso de uso:** cumplir la normativa diaria sin software complejo. El operario reporta por WhatsApp.

### Personas

| Persona | Rol | Lo que necesita |
|---|---|---|
| **Consultor SST** (cliente) | Compra y administra la plataforma para su portafolio | Manejar más empresas, menos tiempo en papeles, dashboard centralizado |
| **Dueño de pyme** (decisor influenciado) | Acepta la recomendación del consultor | Estar al día, evitar multas, no complicarse |
| **Operario/empleado** (usuario final) | Reporta por WhatsApp | Que sea fácil, que sea por WhatsApp, que no le quite tiempo |

---

## 4. Pricing: por portafolio del consultor

### Modelo nuevo (v2.0 — pendiente de validar en entrevistas)

| Plan | Empresas incluidas | Precio/mes (COP) | Precio por empresa |
|---|---|---|---|
| **Starter** | Hasta 10 empresas | $350.000 | ~$35.000 |
| **Pro** | Hasta 25 empresas | $700.000 | ~$28.000 |
| **Scale** | Hasta 50 empresas | $1.200.000 | ~$24.000 |

**Lógica del pricing:**
- El consultor cobra $250K-$680K/mes por empresa. Si SAPHEN le cuesta $28K-$35K por empresa y le permite tomar 10-20 empresas adicionales, el ROI es de 7:1 a 19:1.
- Cada empresa adicional que el consultor puede manejar genera $250K+ de ingreso marginal para el consultor, pero solo $24K-$35K de costo en SAPHEN.
- El escalón por portafolio incentiva al consultor a crecer (más empresas = menor costo unitario).

**Modelo anterior (v1.x — directo a pyme, aún válido como referencia):**
- Esencial: $189.000 COP/mes.
- Integral: $389.000 COP/mes (más elegido).
- Absoluto: $690.000 COP/mes.

**Nota:** los precios v2.0 son hipótesis a validar. El umbral de willingness to pay se medirá en las entrevistas Mom Test (ver `docs/entrevistas-consultores-sst.md`).

---

## 5. Competitive Landscape (actualizado oct. 2026)

### Mapa competitivo

| Segmento | Jugadores | Estado | Oportunidad para SAPHEN |
|---|---|---|---|
| **Nómina/contabilidad SaaS** | Siigo, Alegra, Loggro, Buk, Nominapp, HolaCash, Plutto (YC) | Océano rojo: 8+ jugadores, márgenes comprimidos, guerra de features | Evitar competir aquí de frente |
| **Software SST tradicional** | ISOTools, Isolución, Kawak, Novasoft HCM, SoftExpert, Isismaweb | Empresas medianas/grandes, cotización personalizada, portales que nadie usa | No son competencia directa en micropyme |
| **SST + IA + WhatsApp** | Mentora Colombia ($349K/mes) | Único competidor cercano en IA + WhatsApp + SST | Diferenciarse con multi-agente y consultor-first |
| **Compliance integrado (SST+tax+labor) vía WhatsApp para micropyme** | Nadie | Espacio vacío | **SAPHEN entra aquí** |
| **Herramientas para intermediarios** | AX1 (contadores), Dapta (agentes de IA) | Modelo probado en Colombia, no en SST | Inspiración de distribución, no competencia |

### Análisis de referentes clave

**AX1 (Miguel McAllister):**
- Vende a contadores (Ax1 Studio) **y** a empresas (Ax1 Business). Ax1 Link se conecta a Siigo, su única integración según Portafolio.
- Precio publicado: desde $99.000/mes, con prueba gratis.
- ~3.000 clientes, 15 empleados, proyección de ~$3.000 millones en ventas para 2026, rentable y sin inversión (Portafolio, 1/10/2026). El dato anterior de "~$8 mil millones" era falso.
- Fundador: emprendedor serial (Domicilios.com, Merqueo, Endeavor). Hizo a mano el onboarding de los primeros 1.000 clientes.
- **Lección para SAPHEN:** el método, no la velocidad: un trabajo repetitivo y medible, entrar encima de lo que ya usa el profesional, "herramienta del profesional, no su reemplazo" y onboarding hecho por el fundador.

**Dapta:**
- Pivotó de integración de APIs a agentes de IA para ventas.
- Product-led growth + channel partners.
- Levantó US$6M en 2026.
- **Lección para SAPHEN:** PLG + canal es el modelo de crecimiento. Pero Dapta no toca compliance.

**Mentora Colombia:**
- SG-SST con IA, agente de WhatsApp 24/7, asesoría desde $349K/mes.
- **Diferenciación de SAPHEN:** Mentora vende a la pyme directa; SAPHEN vende al consultor. Mentora solo hace SST; SAPHEN integra SST + tributario + laboral. Mentora no tiene Cerebro Operativo.

### Posición competitiva

SAPHEN ocupa un espacio no disputado: **compliance integrado (SST + tributario + laboral) distribuido vía consultores SST, operado por WhatsApp, para micropymes colombianas.** Ningún competidor combina estos 4 elementos.

---

## 6. Problems & Pain Points

### Del consultor SST (cliente primario)

| Dolor | Evidencia | Implicación |
|---|---|---|
| Techo de portafolio por tiempo administrativo | Pendiente de validar (entrevistas Mom Test, supuesto 1) | Si el cuello de botella es documentación, SAPHEN lo rompe |
| Mantenimiento mensual de evidencia consume horas | Pendiente de validar (supuesto 3) | La automatización libera tiempo para más clientes |
| Herramientas actuales son Excel, Word y Drive | Stack reportado por consultoras piloto | Ninguna herramienta les da trazabilidad |
| Inspección sorpresa expone al consultor | Multas caen sobre la pyme, pero la reputación del consultor se daña | Evidencia auditable en tiempo real = tranquilidad |

### De la micropyme (usuario final)

- **Problema central:** el cumplimiento normativo es continuo, pero se gestiona con papel, WhatsApp y Excel, o con un consultor que va una vez al mes.
- **Costo:** en microempresa, hasta $8,75M por incumplir normas SST y hasta $42M si el incumplimiento causa un accidente mortal; cierre del establecimiento (3-10 días hábiles, 10-30 en reincidencia) con nómina corriendo; responsabilidad civil por culpa patronal.
- **Tensión emocional:** miedo a la inspección sorpresa, al accidente de un trabajador, a quedar sin defensa jurídica.
- **Por qué las soluciones actuales fallan:**
  - Consultores: costosos ($250K-$680K/mes) y solo visitan una vez al mes.
  - Software SST tradicional: pensado para medianas/grandes, portales que los operarios no usan.
  - Excel y Drive: sin validez probatoria ni alertas.

---

## 7. Differentiation

### Diferenciadores defendibles

1. **Consultor-first:** vende al profesional que ya tiene el portafolio, no a la pyme fría.
2. **Compliance integrado:** SST + tributario + laboral en un solo asistente, no solo SST.
3. **WhatsApp nativo:** sin curva de aprendizaje ni instalación para el operario.
4. **Cerebro Operativo:** grafo vivo de la empresa que crece con cada interacción (lock-in).
5. **Micropyme pura:** enfoque exclusivo en 2-50 trabajadores, riesgo I-III.
6. **Evidencia auditable:** usuario, fecha, hora y firma con trazabilidad.

### Por qué elegirlos (para el consultor)

- Cuesta menos que un asistente administrativo ($1.4M+/mes vs $700K/mes plan Pro).
- Permite manejar 2-3x más empresas.
- Dashboard centralizado para todo el portafolio.
- Evidencia lista para auditoría sin visitar cada empresa.

### Por qué elegirlos (para la pyme, dicho por el consultor)

- Cuesta menos que un coordinador SST de planta ($2.1M-$2.3M/mes + prestaciones).
- Todo por WhatsApp.
- Alertas antes de cada vencimiento.

---

## 8. Switching Dynamics (Fuerzas JTBD)

### Para el consultor

- **Push:** techo de portafolio, horas perdidas en Excel, clientes que se quejan de que "no pasa nada entre visitas".
- **Pull:** manejar más empresas, dashboard profesional, evidencia automática, diferenciarse de la competencia.
- **Habit:** "siempre lo he hecho en Excel", ya tiene sus plantillas armadas.
- **Anxiety:** miedo a que la IA cometa errores normativos, a perder el control, a que la herramienta falle en una inspección.

### Para la pyme

- **Push:** multas, visitas de inspección, consultor caro que va una vez al mes, Excel que se pierde.
- **Pull:** todo por WhatsApp, alertas antes de los vencimientos, evidencia firmada, precio menor.
- **Habit:** "siempre lo hemos hecho en papel", inercia con el consultor actual.
- **Anxiety:** miedo a un software nuevo, a que la IA cometa errores legales, a compartir datos de salud y nómina.

---

## 9. Objections & Responses

### Del consultor

| Objeción | Respuesta |
|---|---|
| "Eso me va a reemplazar." | SAPHEN amplifica al consultor, no lo reemplaza. La herramienta automatiza el papeleo; el criterio profesional, las inspecciones y la relación con el cliente siguen siendo del consultor. |
| "Mis clientes no saben usar tecnología." | Los empleados solo responden por WhatsApp — nada que instalar, nada que aprender. El consultor administra todo desde el dashboard. |
| "Ya tengo mis plantillas de Excel." | Excel no tiene trazabilidad, no avisa de vencimientos y no escala. Con 15 empresas quizás alcanza; con 30, no. |
| "Es caro." | ¿Cuánto le costaría contratar un asistente para manejar 15 empresas más? El plan Pro cuesta $700K/mes — menos de la mitad de un asistente. |

### De la pyme (manejada por el consultor)

| Objeción | Respuesta |
|---|---|
| "Es caro." | Comparar con la multa ($8.75M-$42M), el cierre temporal y el costo de un coordinador de planta ($25M+/año). |
| "No tengo tiempo." | Cero curva de aprendizaje. Operación desde WhatsApp. |
| "Ya tengo mi consultor." | SAPHEN es la herramienta del consultor — le da trazabilidad y evidencia en tiempo real entre visitas. |

### Anti-persona

- Empresas de más de 200 trabajadores (necesitan software de gran empresa).
- Consultores que manejan solo 1-3 empresas (no necesitan escalar).
- Negocios sin trabajadores (la obligación de SG-SST aplica desde el primer trabajador).
- Pymes que ya tienen coordinador SST de planta.

---

## 10. Customer Language

- **Cómo describe el consultor su problema:**
  - "Me la paso llenando formatos."
  - "No me da para más de 15 empresas."
  - "Me llaman a las 7pm para preguntarme por un vencimiento."
  - (Pendientes de validar en entrevistas Mom Test)
- **Cómo describe la pyme su problema:**
  - "No tengo tiempo para perseguir firmas."
  - "Tengo carpetas fantasma: el consultor viene una vez al mes y firma dos papeles."
  - "Firmar una planilla física es inútil para la ley."
- **Cómo describen la solución:** "Todo desde WhatsApp", "sin instalar nada", "me avisa antes de cada vencimiento".
- **Palabras a usar:** protegida, organizada, al día, evidencia, trazabilidad, firma digital, desde WhatsApp, sin enredos, portafolio, escalar, automatizar.
- **Palabras a evitar:**
  - "Hasta 500 SMMLV" para pymes (aplica solo a grandes empresas).
  - "Suicidio financiero" y tonos alarmistas.
  - "Sin consultores externos" (el consultor es ahora el cliente, no el enemigo).
  - Términos internos como "Supabase" o "arquitectura" en contenido público.

---

## 11. Brand Voice

- **Tono para el consultor:** profesional, empoderador, directo. "Usted es el experto — nosotros automatizamos el papeleo."
- **Tono para la pyme (vía el consultor):** cercano, tranquilizador, simple. "Duerma tranquilo, estamos pendientes de cada vencimiento."
- **Atributos:**
  1. *Claro:* explica la norma en pesos y pasos concretos.
  2. *Empoderador:* el consultor es el héroe, SAPHEN es la herramienta.
  3. *Simple:* "solo 7 requisitos", "usted solo responde".
  4. *Preciso:* cifras verificables y citadas.
- **Tratamiento:** definir uno solo (tú, usted o vos) y aplicarlo en todo el producto. Actualmente hay inconsistencia entre el bot, la web y el contenido.

---

## 12. Proof Points

**Verificados (investigación normativa, sept. 2026):**
- SMMLV 2026: $1.750.905 (Decreto 1469 de 2025).
- Microempresa (≤10 trabajadores, riesgo I-III): 7 estándares mínimos. 11-50 trabajadores: 21 estándares. Más de 50: 60 estándares (Res. 0312 de 2019).
- Multa por incumplir SST en microempresa: hasta 5 SMMLV ($8.754.525). Por accidente mortal: hasta 24 SMMLV ($42.021.720). Pequeña empresa: hasta 20 SMMLV ($35.018.100), o 150 SMMLV ($262.635.750) por accidente mortal.
- Empresas registradas en Colombia (cierre 2024): 1.739.405. Mipymes: 99,5%.
- Cumplimiento SST promedio: 42% (crítico).
- 70% de empleadores desconocen la normativa SST.
- Accidentes laborales en 2024: 521.226; muertes: 408 (CCS/Fasecolda).
- WhatsApp: penetración del 91,9% a 94% en Colombia.
- Culpa patronal: Sentencia SL1917-2025 confirmó perjuicios de $50M para cónyuge y $25M por hijo, más lucro cesante.
- Mantenimiento mensual SST por consultor: $250.000-$680.000 COP. Implementación: $1.5M-$3.5M.

**Traction (del deck, pendientes de confirmar por escrito):**
- 318 tests pasando en producción (indicador técnico, no prueba social).
- 2 consultoras SST comprometieron pilotos.
- 1 empresa con intención de compra ($500K/mes en asesoría actual).

**No usar sin fuente verificada:**
- "Tasas de apertura de WhatsApp del 95-98%."
- "$95.000 millones en multas en 2025."
- "Multa promedio de $130 millones para una pyme."
- "Hasta 500 SMMLV" para pymes (incorrecto para el segmento).

---

## 13. Unit Economics (modelo consultor-first)

### Por consultor

| Métrica | Valor estimado | Fuente |
|---|---|---|
| Empresas por consultor | 15-25 | Estimación (validar en entrevistas) |
| ARPU/mes (plan Pro) | $700.000 COP | Pricing v2.0 |
| CAC | $50K-$120K COP | Estimación vs $200K-$400K directo |
| LTV (24 meses, churn 5%/mes) | ~$10M COP | Calculado |
| LTV:CAC | ~80:1 a ~200:1 | Muy favorable si se valida |

### Efecto multiplicador

| Modelo | Ventas para llegar a 1.000 empresas | CAC total invertido |
|---|---|---|
| Directo a pyme | 1.000 ventas | $200M-$400M COP |
| Vía consultores (20 emp/consultor) | 50 ventas | $2.5M-$6M COP |
| **Diferencia** | **20x menos ventas** | **~60x menos CAC** |

**Nota:** estos números son hipótesis pre-validación. Se actualizarán después de las entrevistas Mom Test con datos reales.

---

## 14. Go-to-Market: fases

### Fase 0: Validación (actual)
- Ejecutar 7-10 entrevistas Mom Test con consultores SST independientes.
- Validar 3 supuestos: capacidad de portafolio, willingness to pay, mayor dolor operativo.
- Guía de entrevistas en `docs/entrevistas-consultores-sst.md`.
- Criterio de avance: 5+ de 7 validan los 3 supuestos.

### Fase 1: Founder-sales (3 meses)
- Cerrar 3-5 consultores piloto en Bogotá y Bucaramanga.
- Cada consultor trae 10-15 empresas = 30-75 empresas en plataforma.
- Pricing piloto: descuento del 40% sobre el plan Pro ($420K/mes) por feedback semanal.
- Métricas: activación semanal del consultor, empresas onboarded, evidencia generada.

### Fase 2: Escala por referidos (6-12 meses)
- Los consultores satisfechos refieren a colegas (incentivo: 1 mes gratis por cada referido que se quede 3 meses).
- Presencia en eventos de SST y congresos.
- Content marketing: casos de éxito de consultores que triplicaron su portafolio.
- Meta: 50 consultores = 750-1.250 empresas en plataforma.

### Fase 3: Cerebro Operativo (12-18 meses)
- Activar Capa 2: cuentas por pagar, compras, contratos.
- El grafo de la empresa se vuelve indispensable = lock-in.
- Upsell de módulos operativos al mismo consultor y a la pyme directamente.
- Explorar canal de contadores (replicar modelo AX1 con integración Siigo).

---

## 15. Equipo y fase

- **Fundador:** Andrés, AI engineer y estudiante de Ingeniería de Datos. Experiencia en modelado de procesos (SAP Signavio) y soluciones de IA y automatización.
- **Apoyo:** red de NextFellow y ecosistema institucional de la Universidad Santo Tomás.
- **Fase:** validación de modelo consultor-first (Fase 0).

---

## 16. Métricas clave (Lean Analytics)

**OMTM (One Metric That Matters) para esta fase:**
> Número de consultores que pagaron al menos 1 mes.

No es "consultores registrados" (vanity). No es "empresas en la plataforma" (vanity). No es "evidencias generadas" (leading pero no suficiente). Es: cuántos consultores pusieron plata.

**Secuencia PMF (no se salta):**

| Etapa | Pregunta | Estado | Meta |
|---|---|---|---|
| Demand | ¿Alguien quiere esto? | 2 pilotos, 1 intención — señales positivas, no definitivas | 5 consultores pagantes en 90 días |
| Satisfaction | ¿Los que lo usan, lo aman? | No medido | Sean Ellis ≥40% "muy decepcionado si desaparece" |
| Efficiency | ¿Es rentable adquirirlos? | Hipótesis de unit economics | Solo medir con 20+ consultores pagantes |

**Métricas de activación (leading indicators):**
- % de empresas del consultor onboarded en la primera semana
- Evidencias generadas por empresa por semana
- Alertas respondidas vs ignoradas
- NPS del consultor al mes 1

---

## Puntos pendientes

1. **Entrevistas Mom Test:** ejecutar 7-10 entrevistas con consultores SST. Guía en `docs/entrevistas-consultores-sst.md`. Resultados actualizarán supuestos de portafolio, WTP y dolor operativo.
2. **Pricing v2.0:** validar con datos de entrevistas. Los montos actuales son hipótesis.
3. **Web:** todavía muestra Kaizen/Lean/Six Sigma en primer plano. Reordenar para compliance-first.
4. **Error del bot:** dice "62 estándares" para empresas de más de 50 trabajadores. Son 60 (Res. 0312 de 2019).
5. **Voz inconsistente:** el bot mezcla voseo, usted y tú. Definir un tratamiento único.
6. **Plan de contenido:** varios carruseles usan cifras no verificadas ("$130M de multa promedio", "500 SMMLV"). Corregir antes de publicar.
7. **Deck:** actualizar con modelo consultor-first, Cerebro Operativo y pricing por portafolio.
8. **Traction:** confirmar por escrito los 2 pilotos y la empresa con intención de compra.
