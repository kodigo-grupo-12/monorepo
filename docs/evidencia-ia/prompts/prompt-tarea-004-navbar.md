TAREA 004: Navbar inferior de la app (navegación principal estilo MoneyLover)

# CONTEXTO

Repo: kodigo-grupo-12/monorepo (rama main). Trae la estructura de la TAREA 001 (app Expo para Android y web, docs/agents/*.md, GLOSSARY.md, tracker configurado), el splash de la TAREA 002 y el carrusel/login de la TAREA 003; verifica el estado real al empezar y pregúntame si algo no está. Tras el login (cuenta demo con datos ya llenados) el usuario llega a la pantalla de inicio; el navbar de esta tarea vive en la parte inferior de esa pantalla. El grill decide si aparece en las cinco secciones de la app o solo en el home.

El modelo visual de referencia está en kodigo-grupo-12/.github, carpeta Assets: Assets/navbar/modelo-pantalla-navbar.png (captura de MoneyLover en español, tema oscuro). La implementación copia esa anatomía, no la inventa: fila inferior con cinco zonas — Inicio (icono de casa, activo en blanco), Transacciones (icono de billetera), botón circular verde central con +, Presupuestos (icono de alcancía/billetera), Cuenta (icono de persona). Etiquetas y rótulos en gris cuando la pestaña no está activa. La captura tiene las etiquetas cortadas por el ancho de pantalla ("Transaccio…", "Presupues…"); el grill decide si se muestran completas o abreviadas. Sin texto horneado: la app dibuja todo en React.

Vocabulario del tracker: needs-triage (hay que evaluarlo), needs-info (falta información), ready-for-agent (listo para un agente), ready-to-merge (listo para una persona), wontfix (no se va a hacer).

Responde en español.

# MI INTENCIÓN (sin refinar)

"Ahora para la tarea siguiente quiero implementar el navbar de abajo", con la captura de MoneyLover como referencia visual.

# REGLA DE UNIDAD DE TRABAJO

Cada tarea produce su propio spec y sus propios tickets. El glosario (GLOSSARY.md) y los ADRs acumulan entre tareas: se actualizan, no se recrean. Las dependencias de otras tareas se declaran como bloqueo, no se resuelven en esta sesión.

# ALCANCE DE ESTA SESIÓN

Esta sesión no implementa nada. Termina con: GLOSSARY.md y ADRs actualizados + spec de la TAREA 004 + tickets publicados. Prohibido: abrir PRs hacia repos upstream, empujar directo a `main`/`personal`, firmar commits o PRs (sin «Made with Cursor», sin Co-authored-by, sin mención de agente ni herramienta: todo debe leerse como escrito por una persona). Permitido: crear rama de trabajo, editar GLOSSARY.md y docs/, publicar tickets con to-tickets.

# SKILLS

Las skills viven en ~/.agents/skills/<nombre>/SKILL.md y son de invocación manual: se llaman por su slash command o se lee el SKILL.md. Nota: grill-with-docs = grilling + domain-modeling. Si falta alguna skill, avísame antes de continuar.

# SKILLS DE CODE WITH BETO PARA ESTA TAREA

Cargar: cwb-mobile-ui (rol: anatomía del navbar, orden y jerarquía de las cinco zonas, alcanzabilidad del botón central, estados activo/inactivo, etiquetas largas en pantallas angostas) y theming (rol: colores de la barra y del botón verde en tema oscuro, conectados a los tokens ya definidos en el splash y el carrusel).

NO cargar: cwb-ship-coach, cwb-app-launch, cwb-onboarding, local-build, implement, tdd (no aplican a esta sesión de spec; la ejecución es otra tarea).

# PASOS

1. Lee el estado real del repo (estructura de la TAREA 001, splash de la TAREA 002, carrusel/login de la TAREA 003) y confirma conmigo lo que falte. Hecho cuando: tienes un inventario corto del estado actual y yo confirmé los huecos.
2. Ejecuta grill-with-docs conmigo: rondas de preguntas con respuesta recomendada hasta vaciar el árbol de decisiones del navbar (alcance: ¿en qué pantallas vive?, qué hace el botón central +, íconos y etiquetas, comportamiento en Android y web, accesibilidad). Hecho cuando: no quedan preguntas abiertas y GLOSSARY.md y los ADRs necesarios quedan actualizados.
3. Corre to-spec con lo decidido: spec de la TAREA 004. Hecho cuando: la spec está publicada y me la pasas.
4. Corre to-tickets: tickets etiquetados ready-for-agent, o needs-info + qué falta cuando a un ticket le falte información para ejecutarse. Hecho cuando: los tickets están publicados en el tracker.
5. Espera mi confirmación antes de cualquier ejecución. Hecho cuando: me pasas el resumen de la sesión y quedas a la espera de mi «go».

---

## FIRMA Y ATRIBUCIÓN (vale para todo lo que este trabajo produzca: commits, PRs, tickets, comentarios y documentos)

- El cuerpo no lleva «Made with Cursor» ni Co-authored-by.
- Sin firma de asistente ni mención de ninguna herramienta, agente o plataforma: todo se lee como escrito por una persona.
