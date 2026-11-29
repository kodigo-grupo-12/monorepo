# Skills del agente

Estas skills viven en la máquina de desarrollo en `~/.agents/skills/<nombre>/SKILL.md` y son de invocación manual: se llaman por su slash command o el agente lee el `SKILL.md` (traen `disable-model-invocation`, así que el prompt las nombra de forma explícita). Aquí están guardadas en el repositorio para que cualquier agente las descubra y para documentar la entrega.

Origen: se copian del fork `robert-flo/skills` (fork del conjunto de skills de Matt Pocock), instaladas en la máquina de desarrollo en `~/.agents/skills/`.

| Skill | Qué hace | Uso en este proyecto |
| :--- | :--- | :--- |
| `grill-with-docs` | Preguntas de aclaración + modelado del dominio antes de escribir nada (combina `grilling` y `domain-modeling`). | Abrir cada tarea: T004 a T013 empezaron con un grill cerrado. |
| `grilling` | El cuestionario de aclaraciones. | Es la mitad de `grill-with-docs`; va incluida porque la primera la combina. |
| `domain-modeling` | Convertir las respuestas del grill en conceptos y reglas del dominio. | La otra mitad de `grill-with-docs`; de aquí salieron los términos del PRD. |
| `to-questionnaire` | Genera el cuestionario del grill. | Compañera de `grilling`. |
| `to-spec` | Convertir un grill cerrado en un spec numerado. | Cada tarea produce su spec (issues #15, #44, #107 del tracker). |
| `to-tickets` | Partir el spec en tickets con criterio de listo. | Cada spec se publica como issues; la implementación va ticket por ticket. |
| `setup-matt-pocock-skills` | Instala/actualiza el conjunto de skills de Matt Pocock en `~/.agents/skills`. | El paso 0 del flujo en una máquina nueva. |
| `setup-ts-deep-modules` | Guía de módulos profundos en TypeScript. | Estructura de `apps/cuentame/src`. |

El flujo de trabajo del proyecto con estas skills: grill (`grill-with-docs`) → spec (`to-spec`) → tickets (`to-tickets`) → implementación por tickets con revisión humana antes del merge. Los prompts reales de cada tarea están en `docs/evidencia-ia/prompts/`.
