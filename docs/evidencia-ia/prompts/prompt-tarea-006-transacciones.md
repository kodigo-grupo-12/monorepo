TAREA 006: Agregar transacción (modal desde el +, con Firebase y sincronización)

# CONTEXTO

Repo: kodigo-grupo-12/monorepo (rama main). Trae la estructura de la TAREA 001 (app Expo para Android y web, docs/agents/*.md, GLOSSARY.md, tracker configurado), el splash de la TAREA 002, el carrusel/login de la TAREA 003, el navbar global de la TAREA 004 (PRs #33 y #34) y la pantalla Cuenta de la TAREA 005 con el placeholder global "En desarrollo", el toast propio y la fila "Cerrar sesión". Verifica el estado real al empezar y pregúntame si algo no está. Tras el login el usuario sigue llegando a Inicio; ese arranque no cambia.

El modelo visual de referencia está en kodigo-grupo-12/.github, carpeta Assets: Assets/transacciones/modelo-pantalla-transaccion.png (1080x2340, tema oscuro, adaptado de capturas de la app de referencia a las decisiones de este MVP). La implementación copia esa anatomía, no la inventa: header con la X a la izquierda y el título "Agregar transacción" centrado; selector segmentado Gasto / Ingreso con el segmento activo en verde oscuro; fila de cartera "Efectivo" con icono de billetera; monto con badge "USD" estático a la izquierda, cifra grande en verde y subrayado verde; fila "Seleccione categoría" con círculo gris y chevron; fila "Escribir una nota" con icono de notas y el botón circular verde de imagen a la derecha; fila de fecha con icono de calendario, pastilla "miércoles, 25/11/2026" en verde y flechas < > a los lados; botón "Guardar" ancho abajo (gris deshabilitado con el monto vacío, verde habilitado con monto mayor a 0). El bloque gris de teclado al fondo del modelo es SOLO ilustrativo del teclado del sistema: no se construye ningún teclado propio, el monto se escribe con el teclado estándar de Android (input numérico). Sin texto horneado: la app dibuja todo en React. Los iconos se dibujan con vistas, como quedó en la T004 (@expo/vector-icons no está disponible en el SDK).

Queda decidido conmigo (grill cerrado, no se reabre):
- La pantalla abre como modal a pantalla completa con X, SIN navbar. La X cierra sin guardar y regresa a donde estaba el usuario. El navbar sigue visible en todas las pantallas de tabs (regla de la T005); este modal lo tapa por ser de pantalla completa y es la única excepción.
- El botón central + del navbar abre este modal. Esto revoca la decisión de la T005 de que el + no hacía nada; la navegación del ticket #32 queda intacta y el + ahora navega.
- El selector tiene solo Gasto e Ingreso, con Gasto por defecto. Deuda/Préstamo queda fuera del MVP.
- Moneda fija USD: el badge no es editable.
- "Seleccione categoría" es placeholder: tocarla muestra el toast global "En desarrollo" (una vez por visita), igual que las filas de Cuenta. La transacción se guarda sin categoría; el campo queda reservado para cuando existan categorías.
- La cartera queda fija en "Efectivo" en esta pasada (las carteras de la T004 siguen siendo placeholder).
- La nota es opcional. El botón verde de imagen permite elegir una foto de la galería y adjuntarla a la transacción; cómo se persiste (con la transacción o como referencia) lo decide el grill de implementación.
- La fecha arranca en hoy; las flechas < > mueven un día. El calendario completo de la referencia queda fuera de esta pasada.
- "Guardar" con monto vacío o 0 queda deshabilitado (gris) y con monto mayor a 0 habilitado (verde). Al guardar cierra el modal y regresa a donde estaba el usuario, sin pantalla de confirmación.
- Firebase entra en esta pasada y es el issue 1 del spec: proyecto nuevo de Firebase creado por mí con mi correo (el agente no puede crear el proyecto), Firestore en modo prueba, colección "transacciones" con {tipo: gasto|ingreso, monto, nota, fecha, cuenta: demo, imagen?}. Sin Auth real en esta pasada: el login demo de la T003 sigue como está. La sincronización entre dispositivos es el objetivo: escucha en tiempo real (listener) para que una transacción guardada aparezca en otro dispositivo. El modo offline (cwb-local-first) queda fuera de esta tarea.
- Guardar necesita Firebase listo: el flujo no guarda en local como paso intermedio.

Vocabulario del tracker: needs-triage (hay que evaluarlo), needs-info (falta información), ready-for-agent (listo para un agente), ready-to-merge (listo para una persona), wontfix (no se va a hacer).

Responde en español.

# MI INTENCIÓN (sin refinar)

"Vamos a la siguiente pantalla que es la opción de agregar transacciones o el símbolo de más en nuestro navbar." Con Firebase en esta pasada: "ahí guardaremos transacciones y más adelante las categorías y wallets que tenemos de la pantalla T-004 que de momento son placeholders" y "no me interesa tanto el offline, sino que se sincronice entre dispositivos y que integre firebase, porque nos comprometimos a eso". El modelo ya está en Assets/transacciones/modelo-pantalla-transaccion.png; esta tarea lo implementa, conecta Firebase y deja el + funcionando.

# REGLA DE UNIDAD DE TRABAJO

Cada tarea produce su propio spec y sus propios tickets. El glosario (GLOSSARY.md) y los ADRs acumulan entre tareas: se actualizan, no se recrean. Las dependencias de otras tareas se declaran como bloqueo, no se resuelven en esta sesión. La dependencia de esta tarea: el proyecto de Firebase y el google-services.json salen de mí, no del agente.

# ALCANCE DE ESTA SESIÓN

Esta sesión no implementa nada. Termina con: GLOSSARY.md y ADRs actualizados + spec de la TAREA 006 (con la integración de Firebase como issue 1) + tickets publicados. Prohibido: abrir PRs hacia repos upstream, empujar directo a `main`/`personal`, firmar commits o PRs (sin «Made with Cursor», sin Co-authored-by de agentes ni herramientas: todo debe leerse como escrito por una persona). El Co-authored-by humano acordado abajo sí va. Permitido: crear rama de trabajo, editar GLOSSARY.md y docs/, publicar tickets con to-tickets.

# SKILLS

Las skills viven en ~/.agents/skills/<nombre>/SKILL.md y son de invocación manual: se llaman por su slash command o se lee el SKILL.md. Nota: grill-with-docs = grilling + domain-modeling. Si falta alguna skill, avísame antes de continuar.

# SKILLS DE CODE WITH BETO PARA ESTA TAREA

Cargar: cwb-mobile-ui (rol: anatomía del modal, filas, selector segmentado, botón Guardar deshabilitado/habilitado, cierre con X) y theming (rol: colores conectados a los tokens ya definidos — superficie, texto, gris inactivo, verde de acento).

NO cargar: cwb-local-first (el offline queda fuera por decisión mía), cwb-ship-coach, cwb-app-launch, cwb-onboarding, app-icon, local-build, implement, tdd (no aplican a esta sesión de spec; la ejecución es otra tarea).

# PASOS

1. Lee el estado real del repo (estructura de la TAREA 001, splash de la TAREA 002, carrusel/login de la TAREA 003, navbar de la TAREA 004, pantalla Cuenta de la TAREA 005 con placeholder global) y el modelo en .github/Assets/transacciones/modelo-pantalla-transaccion.png; confirma conmigo lo que falte. Hecho cuando: tienes un inventario corto del estado actual y yo confirmé los huecos.
2. Ejecuta grill-with-docs conmigo solo para las decisiones de implementación que faltan (capa y paquete de datos de Firebase, dónde vive la colección y el listener en tiempo real, cómo se adjunta y persiste la imagen, validación del monto, comportamiento en Android y web) sin reabrir lo ya decidido en el CONTEXTO. Hecho cuando: no quedan preguntas abiertas y GLOSSARY.md y los ADRs necesarios quedan actualizados.
3. Corre to-spec con lo decidido: spec de la TAREA 006 con la integración de Firebase como issue 1. Hecho cuando: la spec está publicada y me la pasas.
4. Corre to-tickets: tickets etiquetados ready-for-agent, o needs-info + qué falta cuando a un ticket le falte información para ejecutarse (el de Firebase lleva la dependencia explícita del google-services.json). Hecho cuando: los tickets están publicados en el tracker.
5. Espera mi confirmación antes de cualquier ejecución. Hecho cuando: me pasas el resumen de la sesión y quedas a la espera de mi «go».

---

## FIRMA Y ATRIBUCIÓN (vale para todo lo que este trabajo produzca: commits, PRs, tickets, comentarios y documentos)

- El cuerpo no lleva «Made with Cursor» ni Co-authored-by de agentes o herramientas.
- Sin firma de asistente ni mención de ninguna herramienta, agente o plataforma: todo se lee como escrito por una persona.
- Coautor de esta tarea según el orden acordado: Raúl. TODOS los commits de la T006 llevan al final del cuerpo:

Co-authored-by: raulherndez <116843380+raulherndez@users.noreply.github.com>
