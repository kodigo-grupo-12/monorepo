TAREA 008: Transacciones 100% funcionales (editar y eliminar, sobre la base de la T007)

# CONTEXTO

Repo: kodigo-grupo-12/monorepo (rama main). Trae la estructura de la TAREA 001 (app Expo para Android y web, docs/agents/*.md, GLOSSARY.md, tracker configurado), el splash de la TAREA 002, el carrusel/login de la TAREA 003, el navbar global de la TAREA 004, la pantalla Cuenta de la TAREA 005 y la TAREA 006 (modal de Agregar transacción conectado a Firebase: colección "transacciones", listener en tiempo real, lista en Inicio, semillas; mergeada en el PR #53). La TAREA 007 (colecciones "categorias" y "carteras", sub-pantallas de Cuenta, selector de categoría y de cartera dentro del modal con alta rápida, semillas reconciliadas) está ejecutada en el PR #60 del monorepo, pendiente de mi merge manual.

DEPENDENCIA (bloqueo, no se resuelve en esta sesión): el PR #60 (T007) debe estar mergeado en main antes de ejecutar esta tarea; yo lo mergeo manualmente. El spec se publica igual y la ejecución espera.

Verifica el estado real al empezar y pregúntame si algo no está.

Los modelos visuales de referencia están en kodigo-grupo-12/.github, carpeta Assets/transacciones: Assets/transacciones/modelo-pantalla-inicio-eliminar.png y Assets/transacciones/modelo-modal-editar-transaccion.png (1080x2340, tema oscuro). La implementación copia esa anatomía, no la inventa. Sin texto horneado: la app dibuja todo en React. Los iconos se dibujan con vistas, como quedó en la T004 (@expo/vector-icons no está disponible en el SDK).

Pantalla Inicio con eliminar (Assets/transacciones/modelo-pantalla-inicio-eliminar.png): header "Cuéntame"; la lista de filas de transacción que ya existe (fecha pequeña en gris, nota en blanco, categoría en gris, monto a la derecha) MÁS el icono de papelera en verde al borde derecho de cada fila; abajo, el diálogo de confirmación: tarjeta "¿Eliminar transacción?" con la transacción identificada (nota · monto), botón "Eliminar" en rojo y "Cancelar" en gris. El modelo dibuja el diálogo como tarjeta de referencia; en la app aparece superpuesto a la pantalla.

Modal en modo edición (Assets/transacciones/modelo-modal-editar-transaccion.png): el mismo modal a pantalla completa de la T006 (X arriba a la izquierda, selector Gasto/Ingreso, fila de cartera, monto con subrayado verde, fila de categoría con glifo y chevron, fila de nota con botón verde de imagen, fila de fecha con flechas y pastilla verde, botón Guardar) con tres diferencias: el título dice "Editar transacción", los campos van PRECARGADOS con los datos de la transacción tocada, y Guardar aparece en verde porque los datos precargados son válidos.

Queda decidido conmigo (grill cerrado, no se reabre):
- ALCANCE: la pantalla Inicio queda 100% funcional: AGREGAR (ya funciona desde la T006 y la T007), ELIMINAR y EDITAR transacciones, tanto en gastos como en ingresos. El tab Transacciones del navbar SIGUE placeholder; la lista vive solo en Inicio. Quedan fuera: filtros por tipo, saldo total en Inicio, Deuda/Préstamo, editar o eliminar categorías y carteras, y cualquier cosa offline.
- ELIMINAR: papelera verde visible al borde derecho de cada fila de Inicio (dibujada con vistas, sin dependencias nuevas). Tocar la papelera abre el diálogo "¿Eliminar transacción?" con la transacción identificada, botón Eliminar (rojo) y Cancelar; al confirmar se elimina el documento de la colección "transacciones". Sin deshacer. Cancelar no toca nada.
- La lista y los saldos se actualizan en vivo por el listener: el saldo de cada cartera se CALCULA, nunca se guarda (regla de la T007). Eliminar o editar una transacción se refleja al instante en Inicio y en el saldo de "Mis carteras".
- EDITAR: tocar la fila (fuera de la papelera) abre el modal en modo edición precargado con todo: tipo, cartera, monto, categoría, nota, fecha e imagen. Todo se puede cambiar. Guardar actualiza el documento existente con el mismo id y cierra regresando a donde estaba; la X cierra sin guardar. Las reglas de la T006 se mantienen: teclado estándar para el monto, Guardar gris con monto vacío/0 y verde con monto > 0. Si se cambia el tipo, la categoría que ya no aplica se limpia y se exige elegir otra (misma lógica de la T007). La imagen se puede cambiar o quitar siguiendo el mecanismo que la T006 dejó (compresión hasta 700 KB en 6 rondas; si no baja, se descarta sin avisar).
- La categoría y la cartera siguen las reglas de la T007 en ambos modos: exigidas por Guardar, selector dentro del propio modal, alta rápida disponible.
- El modal en edición sigue sin navbar (la única excepción de la T006 se mantiene).

Vocabulario del tracker: needs-triage (hay que evaluarlo), needs-info (falta información), ready-for-agent (listo para un agente), ready-to-merge (listo para una persona), wontfix (no se va a hacer).

Responde en español.

# MI INTENCIÓN (sin refinar)

"Del navbar la sección <+> agregar transacciones, habían partes que quedaron pendientes porque se necesitaba seleccionar categorías, que es la misma pantalla del menú categorías. Necesito que esa pantalla esté 100% funcional y que se puedan agregar y eliminar transacciones, tanto en ingresos como en gastos. Esa pantalla debe de estar ya terminada, para poder ir cerrando ya." Y sobre editar una transacción: "entra". Los modelos ya están en Assets/transacciones/; esta tarea produce el spec y los tickets para que la siguiente pasada deje Inicio completo: agregar, editar y eliminar.

# REGLA DE UNIDAD DE TRABAJO

Cada tarea produce su propio spec y sus propios tickets. El glosario (GLOSSARY.md) y los ADRs acumulan entre tareas: se actualizan, no se recrean. Las dependencias de otras tareas se declaran como bloqueo, no se resuelven en esta sesión. La dependencia de esta tarea: la T007 mergeada en main (PR #60: colecciones "categorias" y "carteras" y el modal con selector funcionando).

# ALCANCE DE ESTA SESIÓN

Esta sesión no implementa nada. Termina con: GLOSSARY.md y ADRs actualizados + spec de la TAREA 008 con los issues ordenados (eliminar primero, editar después) + tickets publicados. Prohibido: abrir PRs hacia repos upstream, empujar directo a `main`/`personal`, firmar commits o PRs (sin «Made with Cursor», sin Co-authored-by de agentes ni herramientas: todo debe leerse como escrito por una persona). El Co-authored-by humano acordado abajo sí va. Permitido: crear rama de trabajo, editar GLOSSARY.md y docs/, publicar tickets con to-tickets.

# SKILLS

Las skills viven en ~/.agents/skills/<nombre>/SKILL.md y son de invocación manual: se llaman por su slash command o se lee el SKILL.md. Nota: grill-with-docs = grilling + domain-modeling. Si falta alguna skill, avísame antes de continuar.

# SKILLS DE CODE WITH BETO PARA ESTA TAREA

Cargar: cwb-mobile-ui (rol: anatomía de la fila con papelera en Inicio y del modal en modo edición reutilizando el modal de la T006, incluido el diálogo de confirmación) y theming (rol: colores conectados a los tokens ya definidos — superficie, texto, gris inactivo, verde de acento, separador; el rojo del botón Eliminar sale de la paleta existente o se agrega como token con su nombre).

NO cargar: cwb-local-first (el offline queda fuera por decisión mía, el objetivo es la sincronización), cwb-ship-coach, cwb-app-launch, cwb-onboarding, app-icon, local-build, implement, tdd (no aplican a esta sesión de spec; la ejecución es otra tarea).

# PASOS

1. Lee el estado real del repo (T001 a T006 en main, el PR #60 de la T007 y qué trae su rama) y los dos modelos en .github/Assets/transacciones/; confirma conmigo lo que falte, incluida la dependencia. Hecho cuando: tienes un inventario corto del estado actual y yo confirmé los huecos y el estado del PR #60.
2. Ejecuta grill-with-docs conmigo solo para las decisiones de implementación que faltan (dónde vive la lógica de eliminar y editar, cómo se precarga el modal con el documento, qué pasa con la imagen al eliminar, cambiar o quitar, el diálogo en Android y web, el monto y las reglas de Guardar en edición) sin reabrir lo ya decidido en el CONTEXTO. Hecho cuando: no quedan preguntas abiertas y GLOSSARY.md y los ADRs necesarios quedan actualizados.
3. Corre to-spec con lo decidido: spec de la TAREA 008 con los issues ordenados: 1) eliminar transacción (papelera, diálogo de confirmación, borrado en Firestore), 2) editar transacción (modal precargado, actualización del documento). Hecho cuando: la spec está publicada y me la pasas.
4. Corre to-tickets: tickets etiquetados ready-for-agent, o needs-info + qué falta cuando a un ticket le falte información para ejecutarse (y el bloqueo del PR #60 marcado donde aplique). Hecho cuando: los tickets están publicados en el tracker.
5. Espera mi confirmación antes de cualquier ejecución. Hecho cuando: me pasas el resumen de la sesión y quedas a la espera de mi «go».

---

## FIRMA Y ATRIBUCIÓN (vale para todo lo que este trabajo produzca: commits, PRs, tickets, comentarios y documentos)

- El cuerpo no lleva «Made with Cursor» ni Co-authored-by de agentes o herramientas.
- Sin firma de asistente ni mención de ninguna herramienta, agente o plataforma: todo se lee como escrito por una persona.
- Coautor de esta tarea según el orden acordado: Kevin. TODOS los commits de la T008 llevan al final del cuerpo:

Co-authored-by: kevingeogarcia <38563386+kevingeogarcia@users.noreply.github.com>
