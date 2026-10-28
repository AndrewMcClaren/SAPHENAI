# Cómo se diferencian las plataformas de "vibe coding" — 28 de octubre de 2026

**Para qué:** entender cómo compiten Lovable, Replit, v0, Base44 y Bolt en un mercado saturado, y qué se puede aplicar a SAPHEN.
**Cómo se hizo:** búsquedas web del 28/10. Las fuentes son casi todas blogs de comparación, trackers de startups y notas de prensa; varias tienen incentivos comerciales o se contradicen. **Las cifras son estimaciones reportadas, no auditadas.** Antes de citar una cifra en un documento oficial, verificarla en la fuente original.

## Respuesta corta

Casi no se diferencian por la inteligencia artificial (todos usan modelos parecidos). Se diferencian en cinco cosas:

1. **Quién es su usuario** (sin código, desarrollador, equipo de diseño).
2. **Cuánto de la infraestructura traen incluida** (base de datos, acceso, publicación).
3. **Qué tan fácil es irse con el código** (portabilidad frente a encierro).
4. **Qué ecosistema los respalda** (Vercel, Wix, su propio entorno de desarrollo).
5. **Cómo cobran** (créditos, tokens, consumo).

## Cada plataforma

| Plataforma | Usuario | Apuesta | Costo de esa apuesta |
|---|---|---|---|
| **Lovable** | Fundadores sin código que quieren una app completa | Lo más "hecho por ti": interfaz pulida, base de datos incluida (Supabase), código estándar que se puede llevar | Cobra por créditos; cuando se acaban no se puede avanzar (le pasó al proyecto original de SAPHEN) |
| **Replit** | Gente curiosa y técnica, equipos | Entorno completo (programar, probar, publicar) y un agente que trabaja solo durante muchos minutos | Cobro por consumo, difícil de predecir |
| **v0 (Vercel)** | Equipos que ya usan React y Next.js | Interfaces de alta calidad que se publican directo en Vercel; desde febrero de 2026 dice ir hacia aplicaciones completas | Las fuentes discrepan en qué tan completo es en el backend; una prueba lo dejó en último lugar |
| **Base44 (Wix)** | Principiantes y herramientas internas | Todo en una plataforma, sin configurar nada | Encierro: la base de datos no se exporta |
| **Bolt.new (StackBlitz)** | Desarrolladores que quieren control | Editor completo en el navegador, más tecnologías y apps móviles con Expo, Bolt Cloud desde agosto de 2025 | No hay cifras confirmadas de 2026 |

### Cifras reportadas (no auditadas)

- **Lovable:** más de US$500 millones anuales en junio de 2026 (reportado por la empresa); valoración de US$13.300 millones en agosto de 2026 según un agregador (otras fuentes aún citan US$6.600 millones de diciembre de 2025). Estrategia: empresas grandes y compra de equipos (TechCrunch, marzo de 2026).
- **Replit:** unos US$525 millones anuales en abril de 2026 (estimación de Sacra); ronda de US$400 millones en marzo de 2026 con valoración de US$9.000 millones; meta de US$1.000 millones a fin de 2026.
- **Base44:** Wix lo compró en junio de 2025 por unos US$80 millones; unos 2 millones de usuarios y US$100 millones anuales a comienzos de 2026 (reportado). Un solo reseñista habla de precios más altos y soporte más lento después de la compra.
- **Bolt:** US$40 millones de ingresos en 2025 (Sacra); sin cifras confirmadas de 2026.

## El mercado está saturado

- Varias fuentes coinciden en que las funciones se copian rápido y que la ventaja ya no es el código, sino conocer al cliente y tenerlo cerca.
- Una estimación del CEO de Bolt (agosto de 2025) pone la rotación del mercado entre 20 % y 40 %, porque muchos proyectos son de una sola vez. Es una sola fuente y tiene más de un año.
- **Sin confirmar (una sola fuente cada una):** caídas de tráfico (Lovable -40 %, v0 -64 %, Bolt -27 %) y una falla de seguridad de Lovable en abril de 2026 que dejó proyectos expuestos 48 días. No usar como hechos.

## Qué significa para SAPHEN

1. **También se compite por quién es el usuario.** Ellos eligen "el fundador sin código" o "el desarrollador". SAPHEN elige un problema concreto: cumplir la ley por WhatsApp.
2. **La rotación juega a favor, en teoría.** Esas plataformas pierden usuarios porque se construye una vez y se va. Las obligaciones de seguridad laboral se repiten cada mes, así que el uso vuelve solo. **Es una hipótesis**, falta probarla con empresas reales en los pilotos.
3. **No depender de una sola plataforma.** El proyecto original se quedó sin créditos y hubo que pasar al remix. El código está en GitHub y usa una base de datos estándar, así que es portable. Para producción conviene que lo esencial corra en infraestructura propia (ver `docs/inversion-stack-piloto.md`).
4. **Revisar la seguridad de los datos antes de un piloto.** Aunque la falla de abril no está confirmada, SAPHEN guarda datos de trabajadores (Ley 1581). La auditoría del 22/10 (`docs/auditoria-remix-22-oct.md`) ya pide revisar permisos y la política de datos.
5. **No convertirse en ellos.** Cada plataforma suma funciones para atraer clientes más grandes. Es la trampa descrita en `docs/aprendizajes-emprendedores-28oct.md`: la ventaja de SAPHEN es ser simple.

## Fuentes

- [Altar.io: Lovable, Bolt, v0, Replit y Base44](https://altar.io/lovable-vs-bolt-vs-v0-vs-replit-vs-base44/)
- [Taskade: Lovable, Bolt, Replit y Base44](https://www.taskade.com/blog/lovable-bolt-replit-base44)
- [ValueAdd VC: valoración de Lovable](https://valueaddvc.com/blog/lovable-valuation-2026-13-2b-and-500m-arr-how-vibe-coding-actually-makes-money)
- [TechCrunch, 23/03/2026: Lovable busca adquisiciones](https://techcrunch.com/2026/03/23/vibe-coding-startup-lovable-is-on-the-hunt-for-acquisitions/)
- [Fortune, 21/11/2025: el CEO de Lovable y las empresas](https://fortune.com/2025/11/21/lovables-ceo-ai-vibe-coding-enterprise-ambitions-annual-revenue)
- [Sacra: Replit](https://sacra.com/c/replit/)
- [Qovery: Base44 vs Lovable](https://www.qovery.com/blog/base44-vs-lovable)
- [Base44 después de la compra de Wix](https://www.base44devs.com/blog/base44-after-wix-acquisition-what-changed)
- [NxCode: guía de v0](https://www.nxcode.io/resources/news/v0-by-vercel-complete-guide-2026)
- [Sacra: Bolt.new](https://sacra.com/c/bolt-new/)
- [Keyhole Software: tendencias de vibe coding 2026](https://keyholesoftware.com/vibe-coding-trends-2026/)
- [SeedScope: cómo se construyen las startups en 2026](https://seedscope.ai/blog/vibe-coding-is-how-startups-are-being-built-in-2026.-here-is-what-founders-need-to-know.)
- [Host0: estado del vibe coding 2026](https://host0.ai/blog/state-of-vibe-coding-2026)
