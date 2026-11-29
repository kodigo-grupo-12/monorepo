# Nota técnica de la entrega

Esta nota describe cómo se cumplen los cuatro puntos del formato de entrega sobre el monorepo del Grupo 12: la API, la skill, y la evidencia del uso de IA. La app móvil Cuéntame (Expo) ya está descrita en el [README](README.md) y su documentación completa vive en https://kodigo-grupo-12.github.io/documentacion/.

## 1. La API desarrollada con FastAPI

El código está en `services/api/`. Es un servicio REST en Python con FastAPI que expone el libro de transacciones que la app guarda en Firestore: la misma colección `transacciones`, con las mismas reglas del dominio (monto en dólares siempre mayor que cero, lado `gasto` o `ingreso`, fecha obligatoria, saldo calculado al mostrarlo y nunca persistido).

Puntos de entrada:

- `GET /salud`: comprobación de vida.
- `GET /transacciones`: lista el libro con filtros por `tipo`, `desde` y `hasta`.
- `POST /transacciones`: anota un movimiento; rechaza monto cero o negativo y tipos inválidos.
- `GET /transacciones/{id}` y `DELETE /transacciones/{id}`: consulta y borrado.
- `GET /resumen`: saldo y total por categoría calculados al vuelo.

La conexión con Firestore va por su REST v1 con la clave del proyecto (`CUENTAME_PROYECTO_FIREBASE` y `CUENTAME_API_KEY_FIREBASE`); sin credenciales corre con un libro en memoria con semillas de demo, lo mismo que hace la app (ADR-0010). Las pruebas (`pytest tests/`, 11 casos) corren sobre ese repositorio en memoria y cubren las reglas del dominio: rechazo de montos inválidos, filtros, borrado y el cálculo del saldo.

## 2. La skill implementada en `.github/skills/`

El directorio `.github/skills/` guarda las skills que el equipo usó de verdad durante todo el proyecto, copiadas del repositorio que las siembra (`robert-flo/pj-template`, conjunto de Matt Pocock). No son un adorno de la entrega: son las mismas que dirigen el trabajo del agente desde la TAREA 004.

- `grill-with-docs` (con sus piezas `grilling`, `domain-modeling` y `to-questionnaire`): abre cada tarea con preguntas de aclaración y modelado del dominio antes de escribir código.
- `to-spec`: convierte el grill cerrado en un spec numerado.
- `to-tickets`: parte el spec en tickets con criterio de listo.
- `setup-matt-pocock-skills`: instala el conjunto en una máquina nueva.
- `setup-ts-deep-modules`: guía de módulos profundos en TypeScript para `apps/cuentame/src`.

El archivo `.github/skills/README.md` documenta cada una, su origen y en qué tareas se usaron. Cada skill lleva su `SKILL.md` estructurado (nombre, descripción y cuándo usarla) y los archivos auxiliares que traen.

## 3. Cómo la skill modifica o personaliza el comportamiento del agente

Las skills son de invocación manual: el agente las descubre en `~/.agents/skills/` o aquí mismo y las sigue cuando el prompt se lo pide. Al cargarlas, el agente deja de improvisar y trabaja con las reglas del proyecto:

- Con `grill-with-docs`, el agente no implementa nada: primero pregunta lo que falta, cierra decisiones con el dueño (pantalla por pantalla, en español) y solo después pasa al spec. Toda decisión quedó escrita: los grills de T005 (pantalla Cuenta), T006 (botón + y modal de transacción) o T007 (lista de categorías congelada) fijaron el comportamiento exacto que después implementó el código.
- Con `to-spec` y `to-tickets`, el resultado del grill se convierte en un spec numerado y en tickets con criterio de listo, publicados como issues del tracker. La implementación va ticket por ticket y cada uno cierra su issue.
- Con `setup-ts-deep-modules`, la estructura del código TypeScript sigue módulos profundos: interfaces pequeñas, lógica en el interior (por ejemplo `src/agente/config.ts` concentra la configuración del modelo).

El resultado visible: 13 tareas entregadas con el mismo método, decisiones documentadas en ADRs, y un agente que produce código que el dueño puede revisar y mergea él mismo.

## 4. Evidencia del uso consciente de herramientas de IA

- **Prompts reales de las tareas:** `docs/evidencia-ia/prompts/` guarda los prompts entregados a las TAREAS 004 a 013 (9 archivos), cada uno con su bloque de skills y su pie de firma y atribución. Los grills y prompts de T001 a T003 se llevaron en las sesiones del equipo y quedaron plasmados en los issues y ADRs correspondientes.
- **ADRs:** `docs/adr/` registra 19 decisiones de arquitectura, de la app de una sola Expo (0001) al agente con Gemini por Firebase AI Logic (0018) y los compromisos de deudas (0019).
- **Specs y tickets:** los issues del tracker documentan cada spec numerado y su desglose en tickets, con las discusiones del grill.
- **Auditoría de UI:** el recorrido pantalla por pantalla con 41 capturas del build real, publicado en la documentación del proyecto (https://kodigo-grupo-12.github.io/documentacion/auditoria-ui/).
- **Pruebas reales:** los hallazgos de cada corrida (dispatch, CI, despliegue) se convirtieron en aserciones de la suite antes de abrir los PRs; esta misma API se probó con `pytest` antes de este commit.

## Dónde queda cada requisito

| Requisito del formato de entrega | Dónde está |
| :--- | :--- |
| Código fuente de la API con FastAPI | `services/api/` |
| Directorio `.github/skills/` con la skill | `.github/skills/` (8 skills + `README.md`) |
| `SKILL.md` correctamente estructurado | Uno por carpeta en `.github/skills/<nombre>/SKILL.md` |
| README o nota técnica | Este archivo, más el [README](README.md) de la app y el README interno de `services/api/` |
| Evidencia del uso consciente de IA | `docs/evidencia-ia/`, `docs/adr/`, los issues del tracker y la auditoría de UI |
