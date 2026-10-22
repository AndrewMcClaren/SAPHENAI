# Inversión en stack para el piloto: qué comprar con $900.000

**Fecha:** 17 de octubre de 2026 · **Horizonte:** 3 meses de piloto (noviembre a enero) · **Dólar:** se calcula a $3.300 por seguridad (TRM del 15/10/2026: $3.197,65).

## Resumen

1. **Con $900.000 alcanza para un piloto serio de 3 meses**, incluso en el escenario completo (unos $830.000).
2. **Lo más urgente cuesta poco:** IA de pago con protección de datos y WhatsApp real, sin sandbox. Son unos $210.000 por 3 meses, y alcanza aunque no ganes el premio.
3. **El gasto grande es la plataforma:** Lovable Pro y, si el proyecto tiene su propio Supabase, Supabase Pro. Son US$25 al mes cada uno.
4. **El hallazgo más importante no es de plata: es de configuración.** Hoy la IA pasa primero por el gateway de Lovable y, cuando se le acaban los créditos, cae a una clave **gratuita** de Gemini. Esa es la que usa los datos para mejorar los productos de Google, y probablemente explica las fallas del demo.

## Qué usa SAPHEN hoy (revisado en el código exportado)

| Pieza | Qué es | Plan actual | Problema para un piloto con datos reales |
|---|---|---|---|
| Frontend y servidor | TanStack Start sobre Cloudflare Workers | Gratis | Ninguno: el plan gratis de Cloudflare alcanza para un piloto |
| Base de datos y autenticación | Supabase, con autenticación de Lovable Cloud | Probablemente Lovable Cloud gratis | El plan gratis de Supabase no tiene copias de seguridad |
| IA | Gateway de Lovable (`gemini-3-flash-preview`); si falla, Gemini directo (`gemini-2.5-flash`) | Créditos gratis de Lovable y clave gratuita de Gemini | En el nivel gratuito de Gemini, Google puede usar el contenido para mejorar sus productos, y el SG-SST maneja datos de salud |
| WhatsApp | Twilio (`/api/public/twilio/whatsapp`) | Sandbox | El trabajador tiene que mandar un código para unirse, el número es compartido y la inscripción vence |
| Construcción | Editor de Lovable | Plan gratis (créditos diarios limitados) | Pocos créditos para corregir y mejorar durante el piloto |

**Un punto por confirmar en Lovable:** si el proyecto usa **Lovable Cloud** (la base viene incluida) o un **proyecto propio de Supabase**. Eso define si hay que pagar Supabase Pro. Se ve en el panel de Lovable, en la integración con Supabase.

## Precios actuales (octubre de 2026)

| Servicio | Precio | Fuente |
|---|---|---|
| Supabase Pro | Desde US$25/mes por organización. Incluye 8 GB, 7 días de copias de seguridad, sin pausa por inactividad y US$10 en cómputo | supabase.com/pricing |
| Supabase Free | US$0. 500 MB, **sin copias de seguridad** y se pausa tras una semana sin uso | supabase.com/pricing |
| Lovable Pro | US$25/mes según varias fuentes de terceros; el precio no aparece en la página oficial capturada | Blogs de precios 2026 |
| Gemini 2.5 Flash-Lite (pago) | US$0,10 por millón de tokens de entrada / US$0,40 de salida | ai.google.dev/gemini-api/docs/pricing |
| Gemini 3.6 Flash (pago) | US$0,75 entrada / US$3,75 salida hasta el 31/12/2026; sube a US$1,50 / US$7,50 desde el 1/1/2027 | ai.google.dev |
| Gemini, nivel gratuito vs. pago | Gratuito: "contenido usado para mejorar nuestros productos". Pago: "contenido **no** usado" | ai.google.dev |
| Twilio WhatsApp | US$0,005 por mensaje, entrante o saliente, además de la tarifa de Meta | twilio.com/whatsapp/pricing |
| Meta WhatsApp, Colombia | Utilidad: US$0,0008 por mensaje. Marketing: US$0,0125. Desde el 1/10/2026 varios proveedores reportan que también se cobran las respuestas dentro de la ventana de 24 h, a la misma tarifa de utilidad en Colombia | Proveedores (Leadsales, Mercately); la página oficial de Meta no mostró la tabla |
| Límite sin verificar la empresa en Meta | 250 números distintos por cada 24 horas | developers.facebook.com/docs/whatsapp/messaging-limits |

**El límite de 250 alcanza para el piloto.** Con 3 consultores, 9 empresas y unos 90 trabajadores, no hace falta verificar la empresa ante Meta para arrancar. Sí la vas a necesitar más adelante, y para eso conviene tener la SAS constituida.

## Supuestos de uso del piloto

- 3 consultores, 3 empresas cada uno y unos 10 trabajadores por empresa: **90 trabajadores**.
- Unos 15 mensajes por trabajador al mes (cápsula de capacitación, recordatorios, fotos de evidencia y confirmaciones), más los chats de los consultores: **unos 1.700 mensajes al mes**.
- Cada respuesta de IA consume unos 3.000 tokens de entrada y 500 de salida. Con Gemini 3.6 Flash, el gasto de IA da unos **US$7 al mes**, y con Flash-Lite, menos de US$1.

## Tres escenarios (3 meses, a $3.300 por dólar)

| Rubro | A. Mínimo seguro | B. Recomendado | C. Completo |
|---|---|---|---|
| Gemini API de pago (hasta US$10/mes) | $99.000 | $99.000 | $99.000 |
| WhatsApp real con Twilio y Meta (unos US$10/mes) | $99.000 | $99.000 | $99.000 |
| SIM prepago colombiana para el número del bot | $10.000 | $10.000 | $10.000 |
| Lovable Pro (US$25/mes) | — | $247.500 | $247.500 |
| Supabase Pro (US$25/mes), solo si el proyecto **no** está en Lovable Cloud | — | (+$247.500) | $247.500 |
| Dominio propio, por ejemplo .com o .co (1 año) | — | — | $50.000-$100.000 |
| Imprevistos (cambio del dólar, más mensajes) | — | — | $50.000 |
| **Total** | **$208.000** | **$455.500** ($703.000 con Supabase Pro) | **unos $800.000-$850.000** |

- **Escenario A:** arréglatelo con esto si no ganas el premio. Sigues construyendo con el plan gratis de Lovable, o en local con el repositorio de GitHub, y la base gratis de Supabase. A cambio, exporta la base cada semana a mano, porque no hay copias de seguridad.
- **Escenario B:** es el que recomiendo con el premio. Le da al piloto IA protegida, WhatsApp real y créditos para corregir rápido lo que salga.
- **Escenario C:** suma el dominio propio, que se ve más serio frente a los consultores, y un colchón para imprevistos.

## Lo que hay que hacer y no cuesta nada

1. **Cambiar el orden de la IA:** que la clave **de pago** de Gemini sea la principal y quitar la gratuita. Si el gateway de Lovable sigue de principal, confirmar en Lovable cómo trata los datos.
2. **Activar la facturación en Google AI Studio** para que la clave quede en el nivel pago. Es posible que una cuenta nueva de Google Cloud traiga créditos de prueba; verifícalo antes de pagar.
3. **Sacar el WhatsApp del sandbox:** registrar el número de la SIM como remitente en Twilio, crear el portafolio de negocio en Meta y aprobar las plantillas de utilidad (recordatorios y vencimientos).
4. **Ley 1581:** política de tratamiento de datos y autorización expresa de cada trabajador antes del primer mensaje. El prototipo ya pide la autorización al vincular el WhatsApp; falta la política publicada.
5. **Sincronizar Lovable con GitHub**, para que el código quede a tu nombre.
6. **Renombrar el contacto del bot** a "Saphen AI" y quitar el voseo del prompt.

## Orden de compra sugerido

1. **Semana 1:** Gemini de pago, la SIM y el WhatsApp de Twilio en producción. Es lo que vuelve seguro el piloto.
2. **Cuando arranque el primer piloto:** Lovable Pro y, si aplica, Supabase Pro.
3. **Cuando haya un consultor pagando:** el dominio propio.

## Fuentes

- TRM: [Noticias Caracol, 15/10/2026](https://www.noticiascaracol.com/economia/dolar-hoy-15-de-octubre-de-2026-asi-esta-la-trm-este-jueves-so35) · [Portafolio](https://www.portafolio.co/economia/finanzas/precio-del-dolar-hoy-en-colombia-asi-cotiza-la-divisa-tras-un-leve-aumento-504494)
- [Supabase, precios](https://supabase.com/pricing)
- [Gemini API, precios](https://ai.google.dev/gemini-api/docs/pricing)
- [Meta, precios de WhatsApp Business Platform](https://developers.facebook.com/docs/whatsapp/pricing) · [Meta, límites de mensajes](https://developers.facebook.com/docs/whatsapp/messaging-limits)
- [Twilio, precios de WhatsApp](https://www.twilio.com/en-us/whatsapp/pricing)
- Tarifas de Colombia: [Leadsales](https://leadsales.io/blog/whatsapp-business-api-cuanto-cuesta/) · [Mercately](https://blog.mercately.com/?p=30248)
- Lovable Pro: [eesel.ai](https://eesel.ai/blog/lovable-pricing) · [Banani](https://www.banani.co/blog/lovable-pricing-and-credits)
