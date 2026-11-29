TAREA 009: Pantalla Transacciones (tab real con saldo, días, calendario y carteras)

CONTEXTO (sin refinar)
- App "Cuéntame" (Expo, Firebase) en apps/cuentame del monorepo kodigo-grupo-12. El tab Transacciones es placeholder desde la T004/T005; esta tarea lo vuelve pantalla real. Es la segunda pantalla del navbar.
- La referencia visual es la pantalla Transacciones de MoneyLover que entregó el dueño. El diseño exacto que se sigue son los tres modelos en Assets/transacciones/ del repo kodigo-grupo-12/.github (PR #19, mergeado): modelo-pantalla-transacciones.png, modelo-pantalla-calendario-transacciones.png y modelo-pantalla-seleccionar-cartera.png. Si el modelo y este texto chocan, manda el texto.
- El saldo, los días y el filtro dependen de la colección transacciones (listener en tiempo real de la T006), de las colecciones categorias y carteras de la T007 (ya mergeada en main, PR #60) y del mapa fijo de glifos/colores de categorías de la T007.
- DEPENDENCIA: esta tarea va DESPUÉS de la T008 en la cola. Su ejecución espera a que la T008 esté mergeada en main (el spec se publica igual).
- El esquema de carteras sigue siendo {nombre} (T007): NO se agrega tipo (efectivo/tarjeta) en esta pasada.
- Inicio NO se toca: su lista plana, la papelera y la edición de la T008 quedan como están. La propia cara de Inicio es otra tarea futura.

MI INTENCIÓN (sin refinar)
- "lo que se ve es un slider horizontal, donde por fecha se muestran las categorías, se puede deslizar entre ellas y arriba se ve el saldo global"
- "también puedes ver que se puede seleccionar entre carteras, y filtrar los datos solo de esa"
- "navega por días, el saldo no cambia, es fijo y es real"
- "es el saldo real de cuanto hay al día de hoy por la cartera seleccionada, puede ser efectivo o tarjeta de crédito"
- "navega 5 días antes de la última transacción"
- "permite seleccionar un día específico" (el calendario)
- Colores de montos: "como en money lover"
- "Ver informes NO; Mostrar calendario SÍ"
- "una es la principal y la otra es el selector"
- "Inicio es diferente, falta todavía hacer, esto es solo la segunda pantalla del navbar transacciones"

REGLA
- No integra una librería nueva sin pasarla antes por el grill con el dueño.
- No inventa features fuera del modelo ni "mejoras" no pedidas.
- Sin writes directos a Firestore fuera del patrón del listener de la T006.
- PR con secciones Summary, Evidence y Merge Danger; commits de persona, sin firmas de agentes ni herramientas (el coautor humano del pie sí va).

QUEDA DECIDIDO (del grill con Luis, 2026-11-25)
1. El tab Transacciones pasa de placeholder a la pantalla real del modelo modelo-pantalla-transacciones.png.
2. Header: icono de ayuda (?) a la izquierda y selector de cartera centrado en pastilla (icono de cartera + "Total" + chevron), que abre el selector. Sin búsqueda y sin menú ⋮.
3. SALDO: el saldo REAL de cuánto hay HOY para la cartera seleccionada; con "Total" suma las carteras incluidas. Es FIJO: no cambia al navegar entre días. Nunca se guarda, se calcula con el listener (regla de la T007). Formato USD con dos decimales.
4. SLIDER HORIZONTAL POR DÍAS: deslizar cambia el día mostrado; el día activo resaltado (blanco + subrayado) y los demás en gris. El rango del slider va desde 5 días antes de la última transacción hasta HOY. El botón redondo de la derecha (»») salta de vuelta a hoy.
5. RESUMEN DEL DÍA SELECCIONADO: Entrada (azul) / Salida (rojo) / línea / total del día, recalculado con el día y la cartera seleccionados.
6. "MOSTRAR CALENDARIO": acción en verde bajo el resumen (icono de calendario + texto). Abre la vista del modelo modelo-pantalla-calendario-transacciones.png: cabecera del mes con flechas < >, días de la semana L M M J V S D, marcador por día con transacciones (punto azul = ingreso, punto rojo = gasto), HOY con anillo verde y el día seleccionado en círculo verde. Tocar un día lo selecciona y regresa a Transacciones mostrando ese día. "Ver informes" queda FUERA.
7. LISTA DEL DÍA: encabezado con el número del día grande, día de la semana y mes/año, y el total del día a la derecha; debajo, las transacciones de ese día y de esa cartera. Fila: círculo con glifo y color de la categoría según el mapa fijo de la T007, título = nombre de la categoría, subtítulo = nota si existe, monto coloreado como MoneyLover: ingresos en AZUL, gastos en ROJO. Este color nuevo aplica SOLO a esta pantalla; los montos de Inicio siguen blancos por ahora.
8. Las filas de Transacciones son SOLO LECTURA en esta pasada: tocar una fila no hace nada. Editar y eliminar siguen viviendo en Inicio según la T008.
9. SELECTOR DE CARTERA (modelo modelo-pantalla-seleccionar-cartera.png): pantalla con X y título "Seleccionar cartera" (lenguaje único "cartera"; NUNCA "monedero"). Fila "Total" seleccionada por defecto (punto verde + tarjeta resaltada) con el saldo de todo; sección "Incluido en el total" con las carteras y su saldo. Al elegir una cartera, Transacciones filtra saldo y transacciones a esa cartera. Sin EDITAR, sin menú ⋯ por cartera y sin FAB: crear cartera sigue viviendo en Cuenta y en la alta rápida del modal.
10. Fuera de esta tarea: Ver informes, búsqueda, EDITAR monederos, menú ⋮ del header, menú ⋯ por cartera, Deuda/Préstamo, informes, offline y calcar el tab "Presupuestos" del origen.

ALCANCE DE ESTA SESIÓN (spec)
- Issues #69 (pantalla Transacciones), #70 (Mostrar calendario) y #71 (Seleccionar cartera) del monorepo, cerrados desde el PR.
- ADR si aplica (navegación por días + saldo real calculado).
- Modelos ya publicados en Assets/transacciones/ (no se vuelven a generar).
- Verificación en Expo Go con las semillas reales; PR listo para el dueño, que hace el merge.

SKILLS
- Activar primero: grill-with-docs
- De Code With Beto: cwb-mobile-ui, theming
- NO usar en esta tarea: cwb-local-first, cwb-ship-coach, cwb-app-launch, cwb-onboarding, cwb-app-icon, cwb-local-build, implement, tdd

SKILLS DE CODE WITH BETO
- cwb-mobile-ui: anatomía de las tres pantallas nuevas (Transacciones, calendario y selector de cartera) siguiendo los modelos: layout, jerarquía, listas del día y estados activo/inactivo.
- theming: colores y espaciado con los tokens existentes (azul y rojo de montos nuevos de esta pantalla); nada de valores crudos fuera del theme.

PASOS
1. Lee los tres modelos y los issues #69, #70 y #71 antes de escribir código. Hecho cuando: entiendes la anatomía de cada pantalla y qué queda fuera.
2. Publica el spec del grill (si algo del modelo se vuelve imposible, para y pregunta, no improvises). Hecho cuando: las decisiones de este prompt están reflejadas en los issues o en el ADR.
3. Implementa la pantalla Transacciones (issue #69). Hecho cuando: saldo real fijo por cartera, slider por días con el rango correcto, resumen del día, encabezado del día, filas con glifo/color/nota y montos coloreados; pnpm --filter cuentame typecheck y expo export --platform web pasan.
4. Implementa Mostrar calendario (issue #70). Hecho cuando: calendario del mes con marcadores, hoy con anillo, y la selección de un día regresa a Transacciones mostrando ese día.
5. Implementa el selector de cartera (issue #71). Hecho cuando: Total + carteras incluidas con su saldo, la selección filtra saldo y lista, y el lenguaje es "cartera" en toda la pantalla.
6. Verifica en Expo Go con las semillas reales (hoy $515.01 en Efectivo con las semillas de T006/T007; el día 12 muestra la pupusa en rojo; el día 1 muestra Salario en azul; al filtrar por Efectivo el saldo y la lista corresponden) y levanta el PR. Hecho cuando: el PR tiene Summary, Evidence (capturas vs modelos) y Merge Danger.

FIRMA Y ATRIBUCIÓN
- Commits de persona: sin Co-authored-by de agentes ni herramientas, sin "Made with Cursor".
- COAUTOR de esta tarea: Raúl. TODOS los commits de la T009 llevan al final del mensaje:
  Co-authored-by: raulherndez <116843380+raulherndez@users.noreply.github.com>
