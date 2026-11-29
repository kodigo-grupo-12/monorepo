TAREA 007: Categorías y carteras (sub-pantallas de Cuenta, conectadas al modal del +)

# CONTEXTO

Repo: kodigo-grupo-12/monorepo (rama main). Trae la estructura de la TAREA 001 (app Expo para Android y web, docs/agents/*.md, GLOSSARY.md, tracker configurado), el splash de la TAREA 002, el carrusel/login de la TAREA 003, el navbar global de la TAREA 004, la pantalla Cuenta de la TAREA 005 (placeholder global "En desarrollo" con toast propio, fila "Cerrar sesión") y la TAREA 006 (modal de Agregar transacción con Firebase: colección "transacciones", listener en tiempo real, semillas). Verifica el estado real al empezar y pregúntame si algo no está.

DEPENDENCIA (bloqueo, no se resuelve en esta sesión): la T006 debe estar mergeada en main antes de ejecutar esta tarea. Al cerrar el grill, main estaba en el commit de la T005 (9168ac2) y la T006 corría en su rama; si no está mergeada, este spec se publica igual y la ejecución espera.

Los modelos visuales de referencia están en kodigo-grupo-12/.github, carpeta Assets: Assets/categorias/modelo-pantalla-categorias.png y Assets/carteras/modelo-pantalla-carteras.png (1080x2340, tema oscuro, adaptados de capturas de la app de referencia a las decisiones de este MVP). La implementación copia esa anatomía, no la inventa. Sin texto horneado: la app dibuja todo en React. Los iconos se dibujan con vistas, como quedó en la T004 (@expo/vector-icons no está disponible en el SDK).

Pantalla Categorías (Assets/categorias/modelo-pantalla-categorias.png): header con flecha de atrás a la izquierda y título "Categorías"; tabs GASTO / INGRESO (solo dos; Deuda/Préstamo NO existe) con el tab activo en blanco y subrayado; fila verde "+ NUEVA CATEGORÍA" con círculo verde y texto verde en mayúsculas; lista plana de categorías, cada fila con círculo de color y nombre (sin chevron: las categorías no tienen sub-niveles ni pantalla de detalle, y el modelo no muestra ningún indicador de subcategoría). Adaptaciones respecto de la referencia: sin jerarquía padre/sub-categoría, sin candados, sin "Mostrar categorías inactivas", sin búsqueda en el header y sin la sub-etiqueta de cartera bajo cada nombre (las categorías son globales, no pertenecen a una cartera).

Pantalla Mis carteras (Assets/carteras/modelo-pantalla-carteras.png): header con flecha de atrás y título "Mis carteras"; encabezado de sección "Incluido en el total" en gris; filas de cartera con círculo de color con icono de billetera, nombre y saldo debajo en gris; botón flotante verde "+" abajo a la derecha. Adaptaciones: sin búsqueda en el header y sin menú "⋯" por cartera.

Formulario de creación de categoría (Assets/categorias/formulario-nueva-categoria.png, captura de la app de origen): header con flecha de atrás y título "Nueva categoría"; campo Nombre de categoría con icono; selector Gasto/Ingreso tipo radio (Gasto por defecto, mismo criterio del modal de la T006); botón Guardar abajo, gris deshabilitado sin nombre y verde con nombre (patrón de la T006). Adaptación: SIN "Categoría madre" (las categorías son planas). Es una pantalla empujada con navbar visible, no el modal de la T006.

Formulario de creación de cartera (Assets/categorias/formulario-nueva-cartera.png, captura de la app de origen): header con atrás y título "Nueva cartera" con GUARDAR; campo Nombre con icono; Moneda fija USD. Adaptaciones: SIN "Saldo inicial" en el MVP (el saldo nace de transacciones y la semilla del Salario de $600 cubre el demo; si se quiere saldo inicial, se decide conmigo en el grill de implementación como ajuste inicial), SIN "Activar notificaciones", SIN "Excluir del total" y SIN "Conectar cuenta". También es una pantalla empujada con navbar visible.

La fila NUEVA CATEGORÍA abre el formulario de creación de categoría; el botón flotante de Mis carteras y el alta rápida del modal abren el formulario de nueva cartera.

El navbar de la T004 queda visible al fondo de las DOS pantallas con Cuenta activa: estas pantallas son empujadas dentro del stack del tab Cuenta, no modales; la única excepción sin navbar sigue siendo el modal de Agregar transacción de la T006.

Queda decidido conmigo (grill cerrado, no se reabre):
- LENGUAJE ÚNICO: cartera. Ni "wallet" ni "billetera" en la interfaz, el código, las semillas, los ADRs ni los tickets. Las colecciones y variables pueden usar su equivalente técnico (por ejemplo cartera/carteras), pero el concepto y la UI se llaman siempre cartera.
- Datos en Firestore siguiendo el patrón de la T006: colecciones nuevas "categorias" {nombre, tipo: gasto|ingreso} y "carteras" {nombre}, con listener en tiempo real y semillas. Sincronización entre dispositivos: el objetivo de siempre.
- Categorías PLANAS, sin jerarquía, adaptadas a El Salvador. La lista de producción es EXACTAMENTE la siguiente y el agente NO inventa, renombra ni agrega categorías; si en el grill de implementación quisiéramos cambiar un nombre, se decide conmigo primero y se actualiza aquí y en las semillas. Gasto (10): Comida y bebida, Transporte, Compras, Educación, Entretenimiento, Facturas y servicios, Familia, Salud, Invertir, Otros gastos. Ingreso (4): Salario, Otros ingresos, Transferencia entrante, Recolectar intereses. OJO: las categorías que traían las semillas de la T006 eran ejemplos; aquí se reconcilian por estas de producción, no se reinventan.
- El saldo de cada cartera se CALCULA en tiempo real sumando sus transacciones (ingresos menos gastos); nunca se guarda en el documento de la cartera.
- Semilla de transacciones para la demo: un ingreso de categoría Salario por $600 en la cartera Efectivo, para que los gastos posteriores muestren saldo en contra.
- Gestión en Cuenta, alta rápida en el modal: se PUEDE crear categoría nueva (desde la fila NUEVA CATEGORÍA de la pantalla) y cartera nueva (desde el botón flotante de Mis carteras, y alta rápida desde el modal del +). EDITAR y BORRAR categorías o carteras quedan FUERA del MVP, igual que los candados y las categorías inactivas.
- Conexión con el modal del + (revoca a propósito lo aplazado en la T006): "Seleccione categoría" ya no muestra el toast "En desarrollo", abre la lista real de categorías del tipo elegido (Gasto o Ingreso según el selector) y la transacción guarda categoria_id; la fila de cartera del modal ya no está fija en "Efectivo", abre la lista real de carteras (con alta rápida) y guarda cartera_id. El esquema de la colección "transacciones" gana categoria_id y cartera_id.
- Las filas "Mis carteras" y "Categorías" de la pantalla Cuenta ya no empujan el placeholder: navegan a estas dos pantallas reales. Enmienda puntual a la T005: el resto de filas, el bloque de perfil y el Soporte del header siguen con el placeholder global "En desarrollo".

Vocabulario del tracker: needs-triage (hay que evaluarlo), needs-info (falta información), ready-for-agent (listo para un agente), ready-to-merge (listo para una persona), wontfix (no se va a hacer).

Responde en español.

# MI INTENCIÓN (sin refinar)

"Vamos a trabajar con la opción wallets o billeteras y categoría de la pantalla cuenta y + del navbar (agregar transacciones". Y la partición que acordé: "categorías primero y wallets después dentro del mismo spec. Categorías es aditivo y cierra la deuda de T006 directo (selector en el modal, campo en la transacción); wallets toca el modelo de datos entero (cada transacción necesitaría cartera, saldos por cartera, el script de semillas cambia), así que merece sus propios tickets después. La gestión en Cuenta y el alta rápida en el modal me parece la partición correcta". Los modelos ya están en Assets/categorias/ y Assets/carteras/; esta tarea los implementa, los conecta al modal del + y deja los datos en Firestore.

# REGLA DE UNIDAD DE TRABAJO

Cada tarea produce su propio spec y sus propios tickets. El glosario (GLOSSARY.md) y los ADRs acumulan entre tareas: se actualizan, no se recrean. Las dependencias de otras tareas se declaran como bloqueo, no se resuelven en esta sesión. La dependencia de esta tarea: la T006 mergeada en main (Firebase integrado, colección "transacciones" y semillas ya existentes).

# ALCANCE DE ESTA SESIÓN

Esta sesión no implementa nada. Termina con: GLOSSARY.md y ADRs actualizados + spec de la TAREA 007 con los issues ordenados (categorías primero, wallets después) + tickets publicados. Prohibido: abrir PRs hacia repos upstream, empujar directo a `main`/`personal`, firmar commits o PRs (sin «Made with Cursor», sin Co-authored-by de agentes ni herramientas: todo debe leerse como escrito por una persona). El Co-authored-by humano acordado abajo sí va. Permitido: crear rama de trabajo, editar GLOSSARY.md y docs/, publicar tickets con to-tickets.

# SKILLS

Las skills viven en ~/.agents/skills/<nombre>/SKILL.md y son de invocación manual: se llaman por su slash command o se lee el SKILL.md. Nota: grill-with-docs = grilling + domain-modeling. Si falta alguna skill, avísame antes de continuar.

# SKILLS DE CODE WITH BETO PARA ESTA TAREA

Cargar: cwb-mobile-ui (rol: anatomía de las dos pantallas empujadas, tabs, filas con icono, botón flotante, selectors de categoría y cartera dentro del modal) y theming (rol: colores conectados a los tokens ya definidos — superficie, texto, gris inactivo, verde de acento, separador; colores de los círculos de icono desde la paleta).

NO cargar: cwb-local-first (el offline queda fuera por decisión mía, el objetivo es la sincronización), cwb-ship-coach, cwb-app-launch, cwb-onboarding, app-icon, local-build, implement, tdd (no aplican a esta sesión de spec; la ejecución es otra tarea).

# PASOS

1. Lee el estado real del repo (T001 a T005 en main, rama de la T006 y qué trae) y los dos modelos en .github/Assets/categorias/ y .github/Assets/carteras/; confirma conmigo lo que falte, incluida la dependencia. Hecho cuando: tienes un inventario corto del estado actual y yo confirmé los huecos y el estado de la T006.
2. Ejecuta grill-with-docs conmigo solo para las decisiones de implementación que faltan (la semilla del Salario de $600 y el detalle de las semillas de transacciones, dónde viven las colecciones, listeners y semillas, cómo se elige y se crea categoría y cartera dentro del modal, cómo se calcula el saldo en tiempo real, comportamiento en Android y web) sin reabrir lo ya decidido en el CONTEXTO; la lista de categorías ya está cerrada arriba y no es materia del grill. Hecho cuando: no quedan preguntas abiertas y GLOSSARY.md y los ADRs necesarios quedan actualizados.
3. Corre to-spec con lo decidido: spec de la TAREA 007 con los issues ordenados: 1) categorías en Firestore y pantalla, 2) categorías conectadas al modal del +, 3) carteras en Firestore, pantalla y conexión con el modal. Hecho cuando: la spec está publicada y me la pasas.
4. Corre to-tickets: tickets etiquetados ready-for-agent, o needs-info + qué falta cuando a un ticket le falte información para ejecutarse (y el bloqueo de la T006 marcado donde aplique). Hecho cuando: los tickets están publicados en el tracker.
5. Espera mi confirmación antes de cualquier ejecución. Hecho cuando: me pasas el resumen de la sesión y quedas a la espera de mi «go».

---

## FIRMA Y ATRIBUCIÓN (vale para todo lo que este trabajo produzca: commits, PRs, tickets, comentarios y documentos)

- El cuerpo no lleva «Made with Cursor» ni Co-authored-by de agentes o herramientas.
- Sin firma de asistente ni mención de ninguna herramienta, agente o plataforma: todo se lee como escrito por una persona.
- Coautor de esta tarea según el orden acordado: Katherine. TODOS los commits de la T007 llevan al final del cuerpo:

Co-authored-by: KathyArriaza <82059936+KathyArriaza@users.noreply.github.com>
