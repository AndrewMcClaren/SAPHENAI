# ¿La contabilidad es tan urgente como el cumplimiento SST? Y qué copiar de AX1

**Fecha:** 20 de octubre de 2026. **Marco:** "habla con tus usuarios" de Paul Graham (analgésico o vitamina, quién sufre el dolor y si ya improvisa una solución) y Jobs to be Done.
**Fuentes:** la página de AX1 (ax1.co, revisada hoy), la entrevista con Jennifer, el perfil de Jahir y los documentos de `docs/`. Lo que dice "sin verificar" no tiene una fuente pública.

## La respuesta corta

1. **No, no son igual de urgentes. La contabilidad y los impuestos son más urgentes que el SST**, para la pyme y para quien la asesora. Las fechas son fijas, vuelven cada mes y la DIAN sanciona sin tener que ir a visitar a nadie.
2. **Justo por eso la contabilidad es un mal punto de partida para SAPHEN.** Un dolor urgente que todos sienten ya tiene muchos que lo resuelven: Siigo, Alegra, World Office, Loggro y ahora AX1, que hace lo mismo con IA. No tienes ninguna ventaja ahí.
3. **Tu idea de empezar por un pedazo pequeño del cumplimiento y crecer es la correcta.** El pedazo es: **el consultor SST independiente, en el momento en que tiene que demostrar que cumplió** (cierre del mes, reporte de estándares mínimos, inspección). De ahí se crece hacia otras obligaciones que **ese mismo consultor** ya maneja, no hacia la contabilidad.

---

## 1. Qué hace AX1 y cómo lo vende

| Producto | Para quién | Qué hace |
|---|---|---|
| **Ax1 Link** | Contadores y empresas | Un agente de IA que se conecta al software contable que ya usan, **sin migrar datos** |
| **Ax1 Studio** | Contadores y firmas de outsourcing contable | Contabilidad multiempresa: todos los clientes del contador en un solo panel |
| **Ax1 Business** | Empresas | El sistema contable completo: facturación electrónica, inventarios, activos fijos |

- **Lo que automatiza:** causar facturas, calcular retenciones (incluidas las municipales), recibir documentos de la DIAN, enviar acuses de recibo en lote, conciliar bancos y auditar.
- **Precio:** "desde $99.000 al mes". La conciliación bancaria y los acuses en lote se cobran aparte.
- **Cómo vende:** demo por WhatsApp, prueba gratis y una calculadora de ahorro. La página no muestra un programa de aliados para contadores.
- **Lo que promete:** "hasta 95% menos trabajo manual". Un cliente dice que lo que le tomaba 2 semanas a una persona ahora le toma 30 minutos.
- **Verificado el 21/10 (Portafolio, 1/10/2026):** ~3.000 clientes, 15 empleados, sin inversión y una proyección de ~$3.000 millones en ventas para 2026. **Las "~$8.000 millones" del deck eran falsas.** La historia completa está en `ax1-y-competencia-sst.md`.

**Lo que AX1 enseña:** no empezó por la pyme. Empezó por **una tarea repetitiva y medible del contador** (causar facturas) con un dolor que se cuenta en horas. Primero conquistó al intermediario y después le vendió a la empresa.

## 2. Contabilidad frente a SST: cuál duele más

| Criterio | Contabilidad e impuestos | Cumplimiento SST |
|---|---|---|
| **¿Con qué frecuencia vence algo?** | Todos los meses: retención en la fuente, nómina electrónica, seguridad social. El IVA es bimestral o cuatrimestral, y la renta y la exógena, anuales | Todos los meses para el consultor (evidencia, capacitación), pero **casi nada vence con fecha fija que alguien revise**. La autoevaluación es anual |
| **¿Quién hace cumplir?** | La DIAN, automáticamente. La declaración tardía genera sanción aunque nadie venga a revisar | El Ministerio de Trabajo con inspecciones, que son poco probables. **El castigo llega sobre todo después de un accidente** |
| **¿Puede la empresa operar sin cumplir?** | No: sin factura electrónica no puede vender | Sí. Por eso la pyme lo posterga |
| **¿La pyme busca solución?** | Sí. Casi todas tienen contador y muchas pagan un software | **No.** *"Ellos no le dan mucho valor a este sistema de gestión"* (Jennifer) |
| **¿El intermediario sufre el dolor?** | Sí: el contador procesa cientos de documentos por cliente cada mes | Sí: el consultor persigue la evidencia y el espacio para capacitar con cada cliente, cada mes |
| **¿Ya hay solución improvisada?** | Hay software de sobra; lo improvisado es solo lo que falta automatizar | Sí: WhatsApp + correo + Drive + Excel |
| **Competencia** | Saturada: Siigo, Alegra, World Office, Loggro, Helisa y AX1 con IA | Poca en el nicho del consultor independiente por WhatsApp (ver `mapa-competitivo-pg.md`) |
| **Costo de equivocarse** | Muy alto: multas en plata y responsabilidad del contador ante la Junta Central de Contadores. Exigen certificaciones de seguridad (AX1 muestra SOC 2 e ISO 27001) | Alto si hay un accidente, pero el error de un documento rara vez se castiga de inmediato |
| **¿Tienes ventaja?** | Ninguna: ni conocimiento contable, ni integración con la DIAN, ni certificaciones | Algo: un prototipo hecho para SST, conocimiento de la norma y conversaciones con consultores |

### Veredicto

- **Contabilidad:** **analgésico** para la pyme y para el contador. Es un mercado real, grande y ya peleado.
- **SST para la pyme:** **vitamina.** Solo duele cuando llega una inspección o pasa un accidente.
- **SST para el consultor:** **vitamina con momentos de analgésico.** Le duele todos los meses, pero ya se arregla con WhatsApp y Drive. Se vuelve urgente cuando se acerca una inspección o un reporte, cuando llega al tope de clientes o cuando un cliente queda mal (ver `validacion-problema-cumplimiento.md`).

**Qué significa:** la contabilidad tiene más urgencia, pero tú no tienes con qué ganar ahí. El SST tiene menos urgencia, pero tienes espacio y algo de ventaja. La salida no es cambiarse a contabilidad: es **encontrar el pedazo del SST que sí es analgésico** y empezar por ahí.

## 3. La cuña: el pedazo más pequeño del cumplimiento que duele de verdad

Paul Graham diría: empieza con un grupo pequeño que necesite tu producto con urgencia, no con un mercado grande que lo encuentre interesante.

**Candidatos, de más a menos urgente (hipótesis para validar en las llamadas):**

| Cuña | ¿Por qué podría ser analgésico? | Cómo se valida |
|---|---|---|
| **1. La carpeta lista para inspección o auditoría** | Hay un momento con fecha: se acerca una visita del Ministerio, una auditoría de la ARL o la autoevaluación anual. Jennifer: *"lo que no está documentado no existe"* | Pregunta 3 del guion: "¿Cuándo fue la última visita? ¿Qué faltó?" |
| **2. El reporte de estándares mínimos y otros reportes a entidades** | Tiene fecha fija, se repite por cada cliente y por cada entidad. Jahir habló de él en la radio y reporta también ante el RUA, la ARL y el INSQUI | Pregunta 3: "¿Cómo hiciste el último reporte? ¿Cuánto te tomó por cliente?" |
| **3. La evidencia mensual de capacitación** | Es el dolor número 1 de Jennifer, y se repite cada mes | Pregunta 2: "¿Cuál fue la última capacitación que se te cayó?" |
| **4. Las alertas de vencimientos** | Útiles, pero el Excel ya lo hace más o menos | Solo si alguien cuenta que se le pasó una fecha y le costó |

**La regla para escoger:** la cuña es la que aparezca **con consecuencia y con solución improvisada** en al menos 3 de las próximas 5 conversaciones (Jahir, Julieth, Jennifer y 2 más). Hasta entonces, el producto sigue con los 3 trabajos que ya están definidos.

## 4. Cómo crecer después, sin saltar a la contabilidad

El principio: **crecer por lo que el mismo consultor ya hace por sus clientes**, porque así no hay que conseguir un cliente nuevo. El perfil de Jahir muestra el camino: hace SST, gestión ambiental, reportes ante el RUA, sustancias químicas y reportes INSQUI. Además es auditor de ISO 39001 (seguridad vial).

| Etapa | Qué | Por qué en ese orden | Cuándo |
|---|---|---|---|
| **1. Cuña** | SST para el consultor independiente: evidencia, capacitaciones y alertas, con el momento agudo como punta (inspección o reporte) | Es donde tienes prototipo, conversaciones y poca competencia | Ahora hasta el primer pago (noviembre) |
| **2. Otras obligaciones del mismo consultor** | Gestión ambiental (RUA, residuos), sustancias químicas (SGA), plan de seguridad vial (PESV) | Mismo cliente, mismo canal (WhatsApp), mismas evidencias y vencimientos. Solo se agregan reglas | Cuando 3 consultores paguen y **pidan** ampliar (no antes) |
| **3. La parte laboral que toca el SST** | Afiliación a la ARL, exámenes de ingreso y retiro, novedades de personal | Es el puente entre el consultor SST y el contador; la información la dan las mismas personas | Cuando haya 10 o más consultores pagando |
| **4. La pyme directamente (el "Business" de AX1)** | Un plan para la pyme de 20 a 50 trabajadores que tiene un responsable interno | Solo cuando el consultor ya haya probado el valor y algunas pymes lo pidan | Después del primer año |
| **Contabilidad** | **Integrarse, no construir:** conectarse a Siigo, Alegra o AX1 para leer datos de nómina | Competir ahí es pelear contra jugadores con años de ventaja | Solo como integración, si un cliente lo pide |

## 5. Qué copiar de AX1 y qué no

**Copiar:**

| De AX1 | En SAPHEN |
|---|---|
| **Link:** un agente que funciona encima de lo que el cliente ya usa, sin migrar | Llenar las carpetas de Drive del consultor y recibir la evidencia por el WhatsApp que ya usa. Es el antídoto contra la costumbre (ya está en `entrevista-jennifer-notas.md`) |
| **Studio:** un panel con todos los clientes del intermediario | La vista "Mis empresas" (prompt 8 de `plan-lovable-pro-hasta-31-oct.md`) |
| Una promesa medible: "2 semanas en 30 minutos" | Medir en los pilotos cuántas horas al mes se ahorra el consultor por cliente, y prometer solo eso |
| La calculadora de ahorro | La calculadora de `estrategia-anti-inercia.md`, con los números reales de cada consultor |

**No copiar (todavía):**

- **Vender a consultores y a pymes al mismo tiempo.** AX1 puede porque la pyme siente el dolor contable. En SST la pyme no busca solución: venderle directo saldría caro y lento. Por ahora la pyme es la usuaria (responde por WhatsApp) y el consultor es el que paga.
- **Tres productos a la vez.** AX1 los tiene después de años. Tú necesitas uno que un consultor use cada semana.

**Ojo con el precio:** AX1 cobra "desde $99.000 al mes". Un consultor que conozca AX1 va a comparar. Tu plan Starter ($350.000 por 10 empresas) se defiende si muestras el ahorro por cliente, no por funciones.

## 6. Qué hacer con esto esta semana

1. **No cambies el rumbo antes del pitch.** El pitch sigue con SST para el consultor. Si el jurado pregunta por la contabilidad, la respuesta es: "Empezamos por el cumplimiento SST porque ahí el consultor no tiene herramienta; la contabilidad ya está servida por Siigo, Alegra y AX1. Crecemos por las obligaciones que ese mismo consultor maneja: ambiental, seguridad vial y laboral."
2. **En la llamada de hoy con Jahir**, si queda tiempo en la pregunta 3: "Además del SST, ¿qué otras obligaciones les llevas a tus clientes? ¿Cuál te quita más tiempo?" Eso valida la etapa 2 con alguien que ya hace SST y ambiental.
3. **Agrega esa pregunta** a las próximas conversaciones (Julieth, Jennifer, Astrid). Si 3 de 5 consultores llevan además ambiental o seguridad vial, la etapa 2 tiene respaldo.
