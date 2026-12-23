# Guía de uso paso a paso

Las capturas usan cifras inventadas.

## 1. Instala el plan en Android

1. Abre <https://keefmt.github.io/plan-ahorro-app/> en el móvil con Chrome.
2. Toca **Instalar en Android** y acepta.
3. Si no aparece el aviso, toca el menú ⋮ → **Añadir a pantalla de inicio** → **Instalar**.
4. Abre el plan desde el icono nuevo.

La primera vez necesitas conexión. Después funciona sin ella.

El icono abre el plan para una persona. Si queréis uno compartido, entra en la misma página y toca **Abrir el plan para dos personas**.

<img src="docs/capturas/instalar.png" width="260" alt="Página de instalación con el botón Instalar en Android">

### La app con widget

Las webs instaladas no pueden tener widget. Si lo quieres, usa la app:

1. Descarga [mi-ahorro.apk](https://github.com/keefmt/plan-ahorro-app/releases/latest/download/mi-ahorro.apk) en el móvil y ábrelo.
2. Android avisará de que no viene de Play Store. Permite instalar apps desde el navegador y acepta.
3. Mantén pulsada la pantalla de inicio, toca **Widgets** y busca **Mi ahorro**. Puedes cambiar su tamaño.
4. Toca **+** en el widget para apuntar un gasto.

La app y la web guardan los datos por separado. Para pasarlos, descarga una copia desde **Datos** en la web y cárgala en la app con **Cargar una copia**. Después usa solo una de las dos. Si desinstalas la app, se borran sus datos: guarda antes una copia.

<img src="docs/capturas/widget.png" width="300" alt="Widget en tres tamaños con cifras inventadas">

## 2. Rellena tus datos

En la pestaña **Datos**:

1. Escribe lo que cobras por paga y cuántas pagas tienes al año.
2. Pon en **Mi ahorro actual** lo que ya tienes para el piso.
3. Escribe el precio del piso y **Mi parte**: 100 si compras en solitario, 50 si es a medias.
4. Revisa la entrada (20 %), los impuestos y gastos (10 %) y el colchón (3 meses). Son valores orientativos.

El colchón es dinero para imprevistos. El plan lo llena antes de ahorrar para el piso.

El gráfico **Cómo se paga el piso** separa la entrada, los impuestos y la hipoteca.

<img src="docs/capturas/datos.png" width="260" alt="Pestaña Datos con los campos del sueldo y del piso">

## 3. Apunta tus gastos

En la pestaña **Gastos**:

1. Toca un gasto para abrirlo.
2. Escribe el importe total y cada cuánto lo pagas: semanal, mensual, trimestral o anual. El plan calcula cuánto supone al mes.
3. Pon en **Mi parte** el porcentaje que pagas tú: 50 si va a medias, 100 si es solo tuyo.
4. Usa **Añadir gasto** o **Quitar gasto** para completar la lista.

En el plan para dos personas no hay **Mi parte**: eliges **Quién paga** en cada gasto, y en **Datos** pones cómo repartís los comunes.

Arriba verás tus gastos más altos, que es donde más se nota un recorte.

<img src="docs/capturas/gastos.png" width="260" alt="Pestaña Gastos con el gráfico de los gastos más altos">

## 4. Decide cuánto ahorrar

En la pestaña **Resumen**, cambia **Mi ahorro al mes**. En el plan para dos personas, ese dato está en **Datos**.

- La fecha grande indica cuándo tendrías el dinero.
- **Margen** es lo que te queda después de gastar y ahorrar. Si sale el aviso ⚠, no llegas: baja el ahorro o recorta gastos.
- **Cuánto tardo** compara varias cantidades. La barra más corta es el plazo más corto.

<img src="docs/capturas/resumen.png" width="260" alt="Pestaña Resumen con la fecha prevista y el reparto mensual">

## 5. Apunta lo que gastas cada día

En la pestaña **Apuntar** (solo en el plan para una persona):

1. Escribe el importe y en qué ha sido, por ejemplo `12,50 café`. Si fue ayer, añade «ayer».
2. Toca **Añadir gasto**. Se coloca solo en su categoría.
3. Si no acierta, ábrelo en la lista y cambia la categoría. Lo recordará la próxima vez y recolocará los gastos anteriores con el mismo nombre.

Apunta solo tu parte. La cifra grande es lo que te queda del mes: tus gastos semanales y mensuales de comida, transporte y ocio, menos lo apuntado en esas categorías. El alquiler, las suscripciones y los pagos trimestrales o anuales ya están en el plan, así que no hace falta apuntarlos.

Para llegar antes en Android, mantén pulsado el icono de la app y elige **Añadir gasto**.

<img src="docs/capturas/apuntar.png" width="260" alt="Pestaña Apuntar con lo que queda del mes y el gasto por categoría">

## 6. Apunta cada mes lo que has ahorrado

En la pestaña **Seguimiento**, escribe a fin de mes lo que has ahorrado de verdad. Pon 0 si no ahorraste nada.

- **Ahorro real frente al previsto:** si la barra llega a la línea discontinua, has cumplido ese mes.
- **Acumulado:** si la línea azul va por encima de la discontinua, vas por delante del plan.
- Toca un mes en el gráfico para ver sus cifras.

La fecha prevista del Resumen no cambia con el seguimiento: se calcula con el ahorro actual y el ahorro al mes que pongas en el plan. El avance de verdad está en **Progreso real**.

<img src="docs/capturas/seguimiento.png" width="260" alt="Pestaña Seguimiento con el ahorro real y el previsto">

## 7. Guarda una copia

Tus datos solo están en ese navegador. Si borras sus datos o cambias de móvil, los pierdes.

1. Entra en **Datos → Guardar** y toca **Descargar copia con mis datos**.
2. Para recuperarlos, usa **Cargar una copia** y elige ese archivo. Sustituye lo que haya en ese momento.

La copia contiene tus datos: no la publiques ni la envíes a desconocidos. Una copia del plan individual no sirve para el plan de dos personas, ni al revés.

## Usar el Excel

1. Descarga la plantilla [para una persona](https://keefmt.github.io/plan-ahorro-app/plantillas/plan_ahorro_individual.xlsx) o [para dos](https://keefmt.github.io/plan-ahorro-app/plantillas/plan_ahorro_conjunto.xlsx).
2. Escribe solo en las celdas amarillas de **Datos**, **Gastos** y **Seguimiento**.
3. Mira el resultado en **Resumen** y **Calendario**, que se calculan solos.

El Excel y la web no se sincronizan. **Exportar a Excel (CSV)** saca tus gastos y tu seguimiento en un archivo aparte; no rellena la plantilla.

## Problemas frecuentes

| Qué ocurre | Qué hacer |
|---|---|
| Pone «Faltan datos» | Rellena el precio del piso en **Datos** o algún gasto en **Gastos**. |
| Un gasto va a otra categoría | Ábrelo en **Apuntar** y cámbiala: lo recordará. |
| Pone «Sin fecha» | El ahorro al mes está a 0. |
| No aparece «Instalar» | Abre la página en Chrome, no dentro de otra app, y usa el menú ⋮. |
| No ves la última versión | Cierra la app, conéctate a internet y vuelve a abrirla. |
| Han desaparecido los datos | Carga la última copia que descargaste. |
