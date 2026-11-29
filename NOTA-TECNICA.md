# Nota técnica de la entrega

Esta nota describe cómo se cumplen los puntos del formato de entrega sobre el monorepo del Grupo 12. El ejemplo del catedrático era una API con FastAPI; lo que este equipo construyó es la aplicación **Cuéntame**, servida desde este mismo monorepo, y la entrega se documenta sobre eso. La app ya está descrita en el [README](README.md) y su documentación completa vive en https://kodigo-grupo-12.github.io/documentacion/.

## 1. La aplicación servida desde el monorepo

El código de la app está en `apps/cuentame/`: una sola aplicación **Expo** que corre en Android y en la web, para el control personal de ingresos y gastos.

- **Funcionalidad:** cuatro pestañas (Inicio, Transacciones, Agente y Cuenta) con un botón central para anotar un movimiento. Registro, edición y borrado de movimientos con monto en dólares siempre mayor que cero, categoría y fecha obligatoria. Saldo calculado al mostrarlo, nunca persistido. Categorías y carteras como subpantallas de Cuenta, y deudas y préstamos como compromisos con saldo calculado.
- **Sesión y datos:** inicio de sesión con Google; tras el login, la bienvenida permite empezar con datos vacíos o con datos de ejemplo. El libro vive en Cloud Firestore y las reglas dejan a cada sesión tocar solo su propio uid.
- **Agente:** corre dentro de la app y consulta a Gemini mediante Firebase AI Logic (SDK `firebase/ai`, modelo `gemini-3.5-flash-lite`). Un orquestador en la app ejecuta las llamadas de función: el agente solo lee el libro y no escribe movimientos ni categorías.
- **Cómo se sirve:** la web se publica en GitHub Pages desde este monorepo (ADR-0013) y la APK se genera con Expo Build. La misma base de código sirve las dos superficies.

## 2. Las skills implementadas en `.github/skills/`

El directorio `.github/skills/` guarda las skills que el equipo usó de verdad durante todo el proyecto, copiadas del fork `robert-flo/skills` (conjunto de Matt Pocock), las mismas que están instaladas en la máquina de desarrollo en `~/.agents/skills/`. No son un adorno de la entrega: son las que dirigen el trabajo del agente desde la TAREA 004.

- `grill-with-docs` (con sus piezas `grilling`, `domain-modeling` y `to-questionnaire`): abre cada tarea con preguntas de aclaración y modelado del dominio antes de escribir código.
- `to-spec`: convierte el grill cerrado en un spec numerado.
- `to-tickets`: parte el spec en tickets con criterio de listo.
- `setup-matt-pocock-skills`: instala el conjunto en una máquina nueva.
- `setup-ts-deep-modules`: guía de módulos profundos en TypeScript para `apps/cuentame/src`.

El archivo `.github/skills/README.md` documenta cada una, su origen y en qué tareas se usaron. Cada skill lleva su `SKILL.md` estructurado (nombre, descripción y cuándo usarla) y los archivos auxiliares que traen.

## 3. Cómo la skill modifica o personaliza el comportamiento del agente

Las skills son de invocación manual (`disable-model-invocation`): el prompt las nombra de forma explícita y el agente las sigue. Al cargarlas, el agente deja de improvisar y trabaja con las reglas del proyecto:

- Con `grill-with-docs`, el agente no implementa nada: primero pregunta lo que falta, cierra decisiones con el dueño (pantalla por pantalla, en español) y solo después pasa al spec. Toda decisión quedó escrita: los grills de T005 (pantalla Cuenta), T006 (botón + y modal de transacción) o T007 (lista de categorías congelada, sin jerarquía) fijaron el comportamiento exacto que después implementó el código.
- Con `to-spec` y `to-tickets`, el resultado del grill se convierte en un spec numerado y en tickets con criterio de listo, publicados como issues del tracker. La implementación va ticket por ticket y cada uno cierra su issue.
- Con `setup-ts-deep-modules`, la estructura del código TypeScript sigue módulos profundos: interfaces pequeñas, lógica en el interior (por ejemplo `src/agente/config.ts` concentra la configuración del modelo).

El resultado visible: 13 tareas entregadas con el mismo método, decisiones documentadas en ADRs, y un agente que produce código que el dueño revisa y mergea él mismo.

## 4. Evidencia del uso consciente de herramientas de IA

- **Prompts reales de las tareas:** `docs/evidencia-ia/prompts/` guarda los prompts entregados a las TAREAS 004 a 013 (9 archivos), cada uno con su bloque de skills y su pie de firma y atribución. Los grills y prompts de T001 a T003 se llevaron en las sesiones del equipo y quedaron plasmados en los issues y ADRs correspondientes.
- **ADRs:** `docs/adr/` registra 19 decisiones de arquitectura, de la app de una sola Expo (0001) al agente con Gemini por Firebase AI Logic (0018) y los compromisos de deudas (0019).
- **Specs y tickets:** los issues del tracker documentan cada spec numerado y su desglose en tickets, con las discusiones del grill.
- **Auditoría de UI:** el recorrido pantalla por pantalla con 41 capturas del build real, publicado en la documentación del proyecto (https://kodigo-grupo-12.github.io/documentacion/auditoria-ui/).
- **Pruebas reales:** los hallazgos de cada corrida (dispatch, CI, despliegue) se convirtieron en aserciones de la suite antes de abrir los PRs.

## Dónde queda cada requisito

| Requisito del formato de entrega | Dónde está |
| :--- | :--- |
| La aplicación construida y servida desde el monorepo | `apps/cuentame/` (web en GitHub Pages, APK con Expo Build) |
| Directorio `.github/skills/` con la skill | `.github/skills/` (8 skills + `README.md`) |
| `SKILL.md` correctamente estructurado | Uno por carpeta en `.github/skills/<nombre>/SKILL.md` |
| README o nota técnica | Este archivo, más el [README](README.md) de la app y el README interno de `.github/skills/` |
| Evidencia del uso consciente de IA | `docs/evidencia-ia/`, `docs/adr/`, los issues del tracker y la auditoría de UI |
