TAREA 013: Pantalla Cuenta al siguiente nivel (pantallas reales, avisos in-app, animaciones)

CONTEXTO (sin refinar)
- App "Cuéntame" (Expo, Firebase) en apps/cuentame del monorepo kodigo-grupo-12. La Cuenta es hoy la pantalla más espartana: perfil con cinta "CUENTA DEMO", cinco filas que todas caen en el placeholder "En desarrollo" y una salida roja sin confirmación.
- El diseño acordado y aprobado por Luis el 2026-11-26 vive en la página https://wajo.ai/d/3ee3b00c-e601-41a3-9014-35f3646aab8f (investigación de MoneyLover, Spendee y Copilot + las 7 mejoras). NO hay modelo nuevo en Assets: la página manda. Si la página y este texto chocan, manda este texto.
- Dependencias ya en main: navbar de T004, Cuenta real de T005, botón + y modal de T006 con Firestore, carteras/categorías de T007, edición/eliminación de T008, Inicio de T010. La T012 (Inicio mejoras) y la T011 (Agente) NO están mergeadas: NO se espera por ellas; trabajá sobre main actual y mantené los componentes compartidos (avisos, animaciones) en archivos nuevos para no chocar con sus PRs futuros.

MI INTENCIÓN (sin refinar)
- "creo que en la UI es donde más podemos mejorar, no hay animaciones ni notificaciones in-app"
- "recuerda que tenemos que alinear firebase si haces cambios drásticos así que lo mejor es evitarlos, pero algo se puede mejorar"
- "si algo aplica para inicio aplicalo ahi tambien"

REGLA
- CERO cambios de esquema o reglas en Firestore: solo se lee lo que ya existe por el listener actual.
- No integra una librería nueva sin pasarla antes por el grill con el dueño (Animated/LayoutAnimation de React Native alcanza).
- No inventa features fuera de la página ni "mejoras" no pedidas.
- PR con secciones Summary, Evidence y Merge Danger; commits de persona en español, sin firmas de agentes ni herramientas (la coautora humana del pie sí va).
- No force push, no borrar ramas, no tocar main salvo el merge del propio PR (autorizado por Luis el 2026-11-26: "haz merge"; usar --admin si la política lo exige).

QUEDA DECIDIDO (aprobado por Luis el 2026-11-26: "me encanta, pasalo a tickets y spec y aplicalos")
1. Filas de Cuenta a pantallas reales sin backend (issue #98): Categorías reutiliza la de T007 en modo lectura; Mis carteras lista carteras con saldo (solo lectura); Acerca de con versión, créditos del Grupo 12 y enlace al repo; Configuraciones con ajustes LOCALES (animaciones sí/no para accesibilidad, avisos in-app sí/no; AsyncStorage). "En desarrollo" desaparece de Cuenta.
2. Sistema de avisos in-app (issue #99): toast de éxito ("Transacción guardada" al guardar desde el botón +), banner de estado de sincronización (Sincronizado ✓ / Sin conexión, reintentando) del estado del listener existente, errores con reintento. Un componente reutilizable sin librería; aplica en Cuenta e Inicio.
3. Animaciones y microinteracciones (issue #100): contadores animados al entrar, ojito con transición, feedback de presión (escala sutil) en filas y botones, skeletons al cargar, transiciones de empuje del Stack. Transversal.
4. Perfil bien presentado (issue #101): la cinta gris se vuelve un chip limpio con borde verde; avatar con anillo; fuera el chevron suelto; el perfil queda visual sin navegación nueva.
5. Filas en tarjetas y Soporte sin duplicar (issue #102): filas como tarjetas redondeadas como el resto de la app; fuera el botón Soporte (?) del header (la fila queda); Cerrar sesión sigue separada y en rojo.
6. Confirmación al cerrar sesión (issue #103): modal propio "¿Seguro que quieres salir?" (Cancelar / Salir) antes de cerrar. REVIERTE la decisión (7) de la T005; aprobado junto con este spec.
7. Haptics en acciones destructivas (issue #104): vibración corta al eliminar transacción (T008) y al confirmar cerrar sesión; Vibration de React Native.

ALCANCE DE ESTA SESIÓN (spec)
- Spec padre #97 e issues #98, #99, #100, #101, #102, #103 y #104 del monorepo, cerrados desde el PR.
- ADR si aplica (el componente de avisos y los ajustes locales).
- Verificación en Expo Go con las semillas reales; ojo: la demo web (demo@cuentame.com) puede abrir en $0.00 en sesión nueva; la verificación de montos es en Expo Go.
- El PR se mergea en esta pasada (autorización de Luis el 2026-11-26), NO queda esperando al dueño.

SKILLS
- De Code With Beto: cwb-mobile-ui, theming
- NO usar en esta tarea: cwb-local-first, cwb-ship-coach, cwb-app-launch, cwb-onboarding, cwb-app-icon, cwb-local-build, implement, tdd

SKILLS DE CODE WITH BETO
- cwb-mobile-ui: anatomía de Cuenta (perfil, filas en tarjetas, pantallas empujadas desde filas con navbar persistente) y del componente de avisos.
- theming: colores y espaciado con tokens; el verde de la app, el rojo de Cerrar sesión y nada de valores crudos fuera del theme.

PASOS
1. Lee la página del plan y los issues #97 a #104 antes de escribir código. Hecho cuando: entiendes las 7 mejoras, qué queda fuera y la regla de Firestore.
2. Rama tarea-013-cuenta-mejoras desde main. Implementa en orden con UN commit por ticket, de #98 a #104, cada uno con "Closes #n" en el cuerpo y el remolque de la coautora. Hecho cuando: los 7 commits existen.
3. Gates tras cada cambio: pnpm --filter cuentame typecheck y expo export --platform web, ambos código 0. Hecho cuando: pasan limpios.
4. Abre el PR: título en español, "Closes #98 a #104. Spec padre: #97" y secciones Summary, Evidence y Merge Danger. Hecho cuando: el PR existe con las secciones.
5. Mergear el PR (autorizado; --admin si la política lo exige) y cerrar nada más a mano. Hecho cuando: el PR figura MERGED y los issues quedan cerrados por el merge.
6. Reporta: SHAs de cada commit, número y enlace del PR, confirmación del merge y capturas del resultado.

FIRMA Y ATRIBUCIÓN
- Commits de persona: sin Co-authored-by de agentes ni herramientas, sin "Made with Cursor".
- COAUTORA de esta tarea: Katherine. TODOS los commits de la T013 llevan al final del mensaje:
  Co-authored-by: KathyArriaza <82059936+KathyArriaza@users.noreply.github.com>
