# Datos del CENU y supervivencia empresarial para el pitch — 26 de octubre de 2026

**Para qué:** apoyar el nuevo enfoque del pitch ("a la micropyme le cuesta sobrevivir y mantenerse en regla") con cifras oficiales.
**Fuentes:** el repositorio de la datatón (`andresparada-dev/DATATON-DANE-2026`, carpeta `ruta2/entrega`, consultado el 24/10 contra la API del CENU) y el estudio de supervivencia de Confecámaras.

## La API oficial del CENU

| | |
|---|---|
| Base | `https://censoeconomiconacionalurbano.dane.gov.co/backend/api/v1` |
| Documentación (contrato) | `https://censoeconomiconacionalurbano.dane.gov.co/backend/openapi.json` |
| Consulta principal | `POST /structural/general` (variables por municipio, con `codigo` y `conteo`) |
| Módulos disponibles | `GET /structural/modules-universes` |
| Módulo usado | `sectoral_reference_2023` (1.058.881 unidades en el país; año de referencia 2023; resultados preliminares) |
| Cliente listo | `ruta2/ruta2_bogota.py` y el notebook `ruta2/entrega/Ruta2_Bogota_CENU.ipynb` del repo de la datatón |

Es la API del Visor Interactivo, no una API pública documentada para terceros: el DANE anunció para 2026 microdatos en ANDA y una API de interoperabilidad, pero sin documentación publicada todavía. Desde la nube de Claude el dominio del DANE está bloqueado; el notebook corre en Colab o en tu computador.

## Cifras verificadas que sirven para el pitch

### Supervivencia (el problema grande)
- **Solo el 32,1 % de las empresas creadas en Colombia en 2019 seguía activa en 2024** (98.383 de 306.607); **microempresas: 32 %**; pequeñas, medianas y grandes: más del 64 %. Fuente: Confecámaras con BID Invest, octubre de 2025. El estudio anterior (mayo de 2023, cohorte 2017 → 2022) daba 33,5 % en total y 33,4 % en microempresas; la cifra "98.696 de 296.896" que se citaba antes da 33,2 %, no 33,5 %.
- **Entre los factores que el mismo estudio asocia con sobrevivir está la formalización jurídica** (además del tamaño, el crédito y estar en un clúster). Es el puente con SAPHEN: mantenerse en regla no es solo evitar multas, está asociado a permanecer.
- La OCDE está por encima del 40 % a 5 años.

### Cuántas son y cómo son (CENU 2024, año de referencia 2023)
- **Bogotá: 195.755 unidades económicas** visibles. Generan el 48,8 % de los ingresos del país con el 18,5 % de las unidades.
- **El 82,8 % de las unidades de Bogotá tiene de 1 a 5 personas** (país: 87,9 %). La micropyme es la regla, no la excepción.
- **Comercio: 57,2 % de las unidades de Bogotá.** El más grande es el **comercio al por menor (división 47): 92.335 unidades, 47,2 %**. Le siguen comidas y bebidas (23.357) y vehículos y motos (11.089).
- **Ojo:** el sector con más unidades es comercio **al por menor**, no al por mayor. El **al por mayor (46)** tiene 8.592 unidades, pero es el de más potencial: 36,1 % factura más de 1.000 millones al año. En el pitch, decirlo así.
- **Señal de subsistencia:** reparación (95), servicios personales (96) y comercio al por menor (47) suman 106.718 unidades, el 54,5 % de Bogotá.
- **Formalidad nacional:** de las unidades con información, el 49,2 % tiene RUT y el 37,3 % no (tercera entrega del CENU, mayo de 2026, vía El Heraldo y El Tiempo).

### No usar (sin fuente oficial o mal leído)
- "Registro mercantil promedio nacional 47,5 %": fuente local, no confirmada.
- Cifras por localidad o barrio: la API no las publica.
- Sumar pesos o personas de los rangos: son rangos, no montos.

## Cómo se conecta con SAPHEN (propuesta, sin aplicar todavía)

**Historia personal (liderazgo):** "El sábado analizamos con la API del DANE las 195.755 unidades económicas de Bogotá en la datatón del Censo Económico [y quedamos en primer lugar]. Ahí vimos de cerca lo que significa que 8 de cada 10 negocios tengan menos de 6 personas." Antes de decir "primer lugar", ten a mano el certificado o la publicación del resultado.

**Problema:** "Solo 1 de cada 3 microempresas sigue viva a los 5 años. Un negocio de 5 personas no tiene a nadie para planear, vender y además cumplir la ley, y la formalización está entre los factores que más pesan en sobrevivir."

**Solución (sin cambiar el producto):** "SAPHEN le quita una de esas cargas: el cumplimiento, con IA y por WhatsApp. Empezamos por seguridad y salud en el trabajo, a través del consultor que ya acompaña a esas micropymes."

**Lo que no se dice:** que SAPHEN evita que las empresas cierren, ni que ayuda a planear o a decidir a largo plazo. No existe y el jurado lo va a preguntar.
