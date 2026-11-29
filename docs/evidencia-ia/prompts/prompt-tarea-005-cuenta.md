TAREA 005: Pantalla Cuenta (perfil demo, ajustes y cierre de sesión)

# CONTEXTO

Repo: kodigo-grupo-12/monorepo (rama main). Trae la estructura de la TAREA 001 (app Expo para Android y web, docs/agents/*.md, GLOSSARY.md, tracker configurado), el splash de la TAREA 002, el carrusel/login de la TAREA 003 y el navbar global de la TAREA 004 (ya montado tras el login, PR #33); verifica el estado real al empezar y pregúntame si algo no está. Tras el login el usuario sigue llegando a Inicio; ese arranque no cambia en esta tarea.

El modelo visual de referencia está en kodigo-grupo-12/.github, carpeta Assets: Assets/cuenta/modelo-pantalla-cuenta.png (1080x2340, tema oscuro, compilado a partir de tres capturas recortadas de la app de referencia). La implementación copia esa anatomía, no la inventa: header con título "Cuenta" a la izquierda y "Soporte" con icono de interrogación a la derecha; bloque de perfil centrado con avatar circular teal con la inicial "C", banner "CUENTA DEMO", nombre "Cuenta demo" y correo de la cuenta demo, con chevron a la derecha; primera lista con las filas "Mis carteras" (icono de billetera) y "Categorías" (icono de caja); segunda lista con "Soporte" (icono de interrogación), "Configuraciones" (icono de engranaje) y "Acerca" (icono de información); abajo el navbar de la T004 con Cuenta activa. Es una captura de referencia de otra app: copia el patrón, no los assets ni las marcas ajenas. Sin texto horneado: la app dibuja todo en React. Los iconos se dibujan con vistas, como quedó en la T004 (@expo/vector-icons no está disponible en el SDK).

Queda decidido conmigo (grill cerrado, no se reabre):
- Los datos del perfil salen de la cuenta demo que ya existe tras el login (la misma de la T003), no hardcodeados: el avatar muestra la inicial, el nombre es "Cuenta demo" y el correo el de la demo. El banner "CUENTA DEMO" es estático y el "Soporte" del header se mantiene junto con la fila "Soporte", duplicado igual que en la referencia.
- Primera navegación real de la app: los cinco tabs navegan. Cuenta muestra la pantalla real de esta tarea; Inicio, Transacciones y Agente muestran el placeholder. El botón central + sigue sin hacer nada. Esto absorbe la navegación que quedó pendiente en el ticket #32.
- Un solo placeholder global y genérico, minimal, con el texto "En desarrollo", sin parámetros y compartido: lo usan los tabs que aún no tienen pantalla y todos los elementos tocables de Cuenta (las cinco filas, el bloque de perfil y el "Soporte" del header). Al entrar aparece una sola vez un toast "En desarrollo", hecho con componente propio, sin librerías nuevas. Como raíz de tab el placeholder no lleva botón de atrás; empujado desde una fila de Cuenta, sí (además del gesto del sistema).
- El navbar queda visible en TODAS las pantallas después del login, placeholder incluido, hasta que el usuario salga.
- Fila "Cerrar sesión" al final de la lista de Cuenta, después de "Acerca" y separada del grupo, en rojo; el modelo de referencia ya la incluye (icono de apagado). Tocar "Cerrar sesión" cierra la sesión demo al instante, sin confirmación, y regresa al carrusel de bienvenida con el login.
- Las sub-pantallas reales de las cinco filas existen en el roadmap pero no en esta tarea: aquí solo se deja el placeholder.

Vocabulario del tracker: needs-triage (hay que evaluarlo), needs-info (falta información), ready-for-agent (listo para un agente), ready-to-merge (listo para una persona), wontfix (no se va a hacer).

Responde en español.

# MI INTENCIÓN (sin refinar)

"Quiero que armemos la pantalla cuenta, que es la última de nuestro navbar. Te daré las secciones recortadas para que crees una sola pantalla de ejemplo para los agentes. Tiene otras sub pantallas que veremos en tareas posteriores." El modelo ya está en Assets/cuenta/modelo-pantalla-cuenta.png; esta tarea lo implementa y deja la navegación inicial funcionando.

# REGLA DE UNIDAD DE TRABAJO

Cada tarea produce su propio spec y sus propios tickets. El glosario (GLOSSARY.md) y los ADRs acumulan entre tareas: se actualizan, no se recrean. Las dependencias de otras tareas se declaran como bloqueo, no se resuelven en esta sesión.

# ALCANCE DE ESTA SESIÓN

Esta sesión no implementa nada. Termina con: GLOSSARY.md y ADRs actualizados + spec de la TAREA 005 + tickets publicados. Prohibido: abrir PRs hacia repos upstream, empujar directo a `main`/`personal`, firmar commits o PRs (sin «Made with Cursor», sin Co-authored-by, sin mención de agente ni herramienta: todo debe leerse como escrito por una persona). Permitido: crear rama de trabajo, editar GLOSSARY.md y docs/, publicar tickets con to-tickets.

# SKILLS

Las skills viven en ~/.agents/skills/<nombre>/SKILL.md y son de invocación manual: se llaman por su slash command o se lee el SKILL.md. Nota: grill-with-docs = grilling + domain-modeling. Si falta alguna skill, avísame antes de continuar.

# SKILLS DE CODE WITH BETO PARA ESTA TAREA

Cargar: cwb-mobile-ui (rol: anatomía de la pantalla Cuenta, bloques y filas, placeholder global, toast, cierre de sesión y navegación de tabs) y theming (rol: colores del tema oscuro conectados a los tokens ya definidos — superficie, texto, gris inactivo, verde de acento y el rojo de la fila "Cerrar sesión").

NO cargar: cwb-ship-coach, cwb-app-launch, cwb-onboarding, local-build, implement, tdd (no aplican a esta sesión de spec; la ejecución es otra tarea).

# PASOS

1. Lee el estado real del repo (estructura de la TAREA 001, splash de la TAREA 002, carrusel/login de la TAREA 003, navbar de la TAREA 004 montado tras el login) y el modelo en .github/Assets/cuenta/modelo-pantalla-cuenta.png; confirma conmigo lo que falte. Hecho cuando: tienes un inventario corto del estado actual y yo confirmé los huecos.
2. Ejecuta grill-with-docs conmigo solo para las decisiones de implementación que faltan (estructura de rutas para el placeholder global, qué borra el cierre de sesión de la cuenta demo, dónde vive y cómo se dispara el toast, comportamiento en Android y web, accesibilidad), sin reabrir lo ya decidido en el CONTEXTO. Hecho cuando: no quedan preguntas abiertas y GLOSSARY.md y los ADRs necesarios quedan actualizados.
3. Corre to-spec con lo decidido: spec de la TAREA 005. Hecho cuando: la spec está publicada y me la pasas.
4. Corre to-tickets: tickets etiquetados ready-for-agent, o needs-info + qué falta cuando a un ticket le falte información para ejecutarse. Hecho cuando: los tickets están publicados en el tracker.
5. Espera mi confirmación antes de cualquier ejecución. Hecho cuando: me pasas el resumen de la sesión y quedas a la espera de mi «go».

---

## FIRMA Y ATRIBUCIÓN (vale para todo lo que este trabajo produzca: commits, PRs, tickets, comentarios y documentos)

- El cuerpo no lleva «Made with Cursor» ni Co-authored-by.
- Sin firma de asistente ni mención de ninguna herramienta, agente o plataforma: todo se lee como escrito por una persona.
