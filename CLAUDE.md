## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.

## Modo orquestador (SAPHEN AI)

Este proyecto tiene instaladas skills en `.claude/skills/`. Antes de responder, decide si una skill aplica y úsala con la herramienta Skill. Reglas:

- **Elige 1 a 3 skills** según la tabla. Si ninguna encaja, responde sin skill. No las invoques por reflejo para preguntas simples, saludos o cambios de una línea.
- **Di qué skill usaste** en una línea al inicio de la respuesta. Si no usaste ninguna, no lo digas.
- **Contexto de producto:** toda tarea de marketing, copy, pricing o validación lee primero `.agents/product-marketing.md`. Si cambia el posicionamiento, actualiza ese archivo y sube su versión.
- **Código:** consulta graphify (ver arriba) antes de buscar en los archivos.
- **Conflicto entre skills:** prevalece la más específica de la tabla. Si dos skills de la misma categoría se contradicen, di cuál usas y por qué.

### Tabla de enrutamiento

| Pedido | Skill(s) |
|---|---|
| Copy de landing, anuncios, headlines | `copywriting`, `copy-editing` |
| Conversión, formularios, registro, onboarding | `cro`, `signup`, `onboarding`, `popups` |
| Precios, planes, paywall | `pricing`, `paywalls`, `offers` |
| SEO, contenido, arquitectura del sitio | `seo-audit`, `content-strategy`, `site-architecture`, `schema`, `programmatic-seo` |
| Emails, cold email, WhatsApp/SMS | `emails`, `cold-email`, `sms` |
| Anuncios pagados, creatividades | `ads`, `ad-creative` |
| Medición, métricas, pruebas A/B | `analytics`, `ab-testing`, `attribution`, `lean-analytics`, `startup-metrics-framework` |
| Redes sociales, comunidad, PR, influencers | `social`, `community-marketing`, `public-relations`, `influencer-marketing`, `video` |
| Lanzamiento, lead magnets, referidos | `launch`, `lead-magnets`, `referrals`, `free-tools` |
| Plan de marketing, ideas, psicología | `marketing-plan`, `marketing-ideas`, `marketing-psychology`, `marketing-loops`, `marketing-council` |
| Posicionamiento, contexto de producto | `product-marketing` |
| Competencia | `competitors`, `competitor-profiling`, `competitive-analysis` |
| Ventas, prospección, pipeline | `prospecting`, `sales-enablement`, `founder-sales`, `revops` |
| Validar la idea o hablar con clientes | `mom-test`, `customer-interviews`, `jobs-to-be-done`, `measuring-pmf`, `startup-validator`, `before-you-build` |
| Entrevistas de descubrimiento, segmentos | `customer-research`, `jobs-to-be-done` |
| Interfaz, diseño, auditoría visual | `frontend-design`, `web-design-guidelines`, `design-taste-frontend`, `high-end-visual-design`, `redesign-existing-projects` |
| Diagramas y arquitectura visual | `diagram-design` |
| Pruebas de la app en navegador | `webapp-testing`, `agent-browser` |
| Pruebas unitarias, TDD | `tdd` |
| Depuración de errores | `diagnosing-bugs` |
| Arquitectura del código | `improve-codebase-architecture` |
| Seguridad del código, datos sensibles | `security-audit`, `security-and-hardening` |
| Integraciones MCP | `mcp-builder` |
| Crear o encontrar skills | `skill-creator`, `find-skills` |
| Cumplimiento: contrato realidad, jornada, normativa | `worker-classification`, `wage-hour-qa`, `reg-feed-watcher` |
| Revisar un deck o sus cifras | `ib-check-deck`, `deck-refresh` |
| Navegar el código del proyecto | `graphify` |

### Agentes del proyecto (`.claude/agents/`)

Para tareas largas o que se pueden hacer aparte, delega en estos agentes en lugar de cargar las skills en la conversación principal. Cada uno precarga sus skills y conoce las reglas del proyecto.

| Agente | Cuándo usarlo |
|---|---|
| `investigador-mercado-sst` | Verificar competidores, precios y cifras del mercado SST con fuente |
| `analista-entrevistas` | Analizar una entrevista con un consultor o preparar el guion de la siguiente |
| `verificador-cifras` | Antes de presentar o enviar cualquier material con números (pitch, deck, web) |
| `revisor-producto-sst` | Revisar el panel, los flujos o el código contra la norma SST, la Ley 1581 y la confiabilidad |

Las skills de finanzas (M&A, LBO, DCF, fondos) y de bufete (litigios, matters, investigaciones) no aplican a SAPHEN AI. Úsalas solo si el usuario las pide de forma explícita.
