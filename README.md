# Plan de ahorro

Calcula cuánto puedes ahorrar cada mes y cuándo tendrás el dinero para la entrada de un piso. Apunta tus gastos y se clasifican solos. Funciona en el móvil y en Excel.

No hay que crear una cuenta y tus datos no salen del dispositivo, salvo que tú los compartas.

**Contenido:** [Instalar](#-instalar-en-android) · [Qué puedes hacer](#qué-puedes-hacer) · [Primeros pasos](#primeros-pasos) · [Capturas](#capturas) · [Analizar con Claude](#analizar-con-claude) · [SMS del banco](#sms-del-banco) · [Cómo se calcula](#cómo-se-calcula) · [Otras formas de usarlo](#otras-formas-de-usarlo) · [Privacidad](#privacidad) · [Preguntas frecuentes](#preguntas-frecuentes)

## [📲 Instalar en Android](https://keefmt.github.io/plan-ahorro-app/)

1. Abre el enlace en el móvil con Chrome.
2. Toca **Instalar en Android**. Si no aparece el aviso, usa el menú ⋮ → **Añadir a pantalla de inicio** → **Instalar**.
3. Ábrelo desde el icono. Después de la primera vez, también funciona sin conexión.

## [⬇️ Descargar la app con widget (APK)](https://github.com/keefmt/plan-ahorro-app/releases/latest/download/mi-ahorro.apk)

Muestra en la pantalla de inicio lo que te queda del mes y un botón para apuntar gastos. Necesita Android 8 o posterior y no pide permisos. Sus datos van aparte de los de la web: usa solo una de las dos.

<img src="docs/capturas/widget.png" width="300" alt="Widget en tres tamaños con lo que queda del mes y el gasto por categoría"> <img src="docs/capturas/widget-graficos.png" width="300" alt="Widget de gráficos en tres tamaños con lo gastado frente a lo previsto y los seis últimos meses">

**[Guía de uso paso a paso](GUIA.md)**

## Qué puedes hacer

- **Saber cuándo llegas.** Pon el precio del piso, tus ingresos y tu presupuesto, y verás la fecha prevista. Si cambias el ahorro al mes, se recalcula al momento.
- **Apuntar un gasto en segundos.** Escribe, por ejemplo, `12,50 café`: la categoría se marca sola y, si la corriges, la recuerda.
- **Ver lo que te queda del mes**, en total y por categoría, en la app y en el widget.
- **Comparar el gasto estimado y el gasto hecho** con tu sueldo y con el presupuesto que te marcas.
- **No apuntar el alquiler ni las suscripciones.** Se ponen solos cada mes y puedes cambiar su importe cuando varíe.
- **Comparar lo ahorrado con lo previsto**, mes a mes.
- **Entender tus gastos con cuatro gráficos**: si vas bien este mes, en qué se va el dinero, si gastas más que antes y si llegarás a tiempo. En Android, también en un widget.
- **Importar gastos con Claude** a partir de capturas o extractos del banco. Es una función [en pruebas](#analizar-con-claude).
- **Apuntar gastos desde los SMS del banco**, solo en la app de Android. Es una función [en pruebas](#sms-del-banco).
- **Hacer un plan para dos personas**, con el reparto de los gastos comunes.

## Primeros pasos

1. En **Plan → Tus datos**, escribe el precio del piso, qué parte pagas, tus ingresos y lo que ya tienes ahorrado.
2. En **Gastos → Presupuesto**, marca cuánto quieres gastar al mes y revisa tus gastos habituales.
3. En **Plan**, ajusta el **Ahorro al mes** hasta que te convenzan la fecha y el margen.
4. Durante el mes, toca **Apuntar gasto** cada vez que gastes. A fin de mes, escribe en **Ahorro** lo que has ahorrado de verdad.

La [guía](GUIA.md) explica cada pantalla con más detalle.

## Capturas

Las cifras son inventadas.

| Inicio | Gastos | Apuntar |
|---|---|---|
| <img src="docs/capturas/resumen.png" width="240" alt="Inicio con la fecha prevista, lo que queda del mes y las barras de gasto estimado y gasto hecho"> | <img src="docs/capturas/gastos.png" width="240" alt="Lo que queda en cada categoría y los gastos apuntados"> | <img src="docs/capturas/apuntar.png" width="240" alt="Hoja para apuntar un gasto con la categoría ya marcada"> |

| Gráficos | Presupuesto |
|---|---|
| <img src="docs/capturas/graficos.png" width="240" alt="Gráficos con lo gastado frente a lo previsto y cada categoría frente a lo normal"> | <img src="docs/capturas/presupuesto.png" width="240" alt="Presupuesto del mes con el sueldo, el presupuesto marcado y las barras de gasto estimado y gasto hecho"> |

| Ahorro | Plan | Plan para dos |
|---|---|---|
| <img src="docs/capturas/seguimiento.png" width="240" alt="Ahorro real de cada mes frente al previsto"> | <img src="docs/capturas/datos.png" width="240" alt="Ahorro al mes y lo que necesitas"> | <img src="docs/capturas/conjunto.png" width="240" alt="Resumen del plan para dos personas"> |

## Analizar con Claude

> [!NOTE]
> En pruebas: falta comprobarla con la app real de Claude.

Claude lee tus capturas, PDF, CSV o Excel del banco y prepara la lista de gastos. Necesitas la app de Claude y tu propia cuenta; no hacen falta claves ni pagar la API. Cada análisis cuenta para el límite de uso de tu plan de Claude.

1. En **Gastos → Este mes**, toca **Analizar con Claude** y elige el mes y los archivos.
2. Toca **Abrir en Claude** y envía la petición, que ya va escrita.
3. Comparte la respuesta con Mi ahorro, o cópiala y toca **Pegar respuesta**.
4. Revisa los movimientos, corrige lo que haga falta y guarda. Solo se guarda lo que marques, y puedes deshacer la importación entera.

<img src="docs/capturas/analizar.png" width="240" alt="Lista de movimientos inventados para revisar antes de guardar">

Los archivos que elijas salen del móvil y los recibe Anthropic: tapa antes los números de cuenta y de tarjeta. Tu sueldo no se añade a la petición, y el presupuesto por categorías solo va si lo activas. Claude puede equivocarse, así que comprueba los importes.

## SMS del banco

> [!NOTE]
> En pruebas: falta comprobarla con SMS reales. Solo está en la app de Android, no en la web.

Si tu banco te avisa por SMS de cada pago, la app puede apuntarlo. Entiende los formatos habituales y, si el tuyo es distinto, se lo enseñas con un ejemplo. Ningún gasto cuenta hasta que lo confirmas.

Compartes o pegas cada SMS: la app no pide permiso para leerlos. El mensaje no sale del móvil ni se guarda, solo el importe, el comercio y la fecha.

<img src="docs/capturas/sms.png" width="240" alt="Gasto inventado leído de un SMS, listo para revisar">

Hay otro APK que lee solo los mensajes nuevos de los remitentes elegidos. No está publicado: Play Protect bloqueó su instalación en un móvil real.

## Cómo se calcula

- **Lo que necesitas** es el colchón para imprevistos, tu parte de la entrada y los impuestos y gastos de la compra.
- **La fecha prevista** sale de lo que ya tienes y del ahorro al mes. Primero se llena el colchón y después se ahorra para el piso.
- **Lo que queda del mes** es el presupuesto que te marcas menos lo gastado. Si no te marcas ninguno, se usa el gasto estimado: todo lo semanal y mensual. El alquiler y las suscripciones se dan por pagados desde el día 1, aunque no los apuntes.

La entrada (20 %), los impuestos y gastos (10 %) y el colchón (3 meses) son valores orientativos. Cámbialos en **Plan → Supuestos del cálculo**. No se incluyen intereses y el resultado no es asesoramiento financiero.

## Otras formas de usarlo

| Versión | En el navegador | Excel |
|---|---|---|
| Para una persona | [Abrir](https://keefmt.github.io/plan-ahorro-app/app.html) | [Descargar](https://keefmt.github.io/plan-ahorro-app/plantillas/plan_ahorro_individual.xlsx) |
| Para dos personas | [Abrir](https://keefmt.github.io/plan-ahorro-app/conjunto.html) | [Descargar](https://keefmt.github.io/plan-ahorro-app/plantillas/plan_ahorro_conjunto.xlsx) |

## Privacidad

- Las plantillas están a cero. Este repositorio solo sirve para descargar la app y no contiene datos personales.
- Lo que escribes se guarda en tu navegador o en la app, y no se envía a ningún servidor.
- La app de Android no pide permisos, ni siquiera el de internet.
- Solo salen datos si tú los sacas: al descargar una copia, al exportar a CSV o al compartir archivos con Claude.
- Si borras los datos del navegador o desinstalas la app, los pierdes. Descarga una copia desde el menú ⋮ y recupérala con **Cargar una copia**.
- Esa copia sí contiene tus datos: no la subas a sitios públicos.

## Preguntas frecuentes

**¿Uso la web o la app?** La app, si quieres el widget. La web, si prefieres no instalar un APK. Cada una guarda sus datos: para pasarlos, descarga una copia en una y cárgala en la otra.

**¿Por qué avisa Android al instalar el APK?** Porque no viene de Play Store. Permite la instalación desde tu navegador y continúa.

**¿Cómo actualizo la app?** Descarga el APK nuevo e instálalo encima, sin desinstalar la anterior. Así conservas tus datos. Aun así, guarda antes una copia.

**¿Se sincroniza entre dos móviles?** No. Puedes pasar los datos con una copia, pero al cargarla se sustituye lo que hubiera.

**¿Funciona en iPhone?** La app con widget es solo para Android. El plan se puede abrir en el navegador, pero no se ha probado en iPhone.

Hay más soluciones en [Problemas frecuentes](GUIA.md#problemas-frecuentes).
