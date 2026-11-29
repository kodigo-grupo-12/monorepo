TAREA 010: Pantalla Inicio (la pantalla de bienvenida con saldo, carteras, gráfico y recientes)

CONTEXTO (sin refinar)
- App "Cuéntame" (Expo, Firebase) en apps/cuentame del monorepo kodigo-grupo-12. El tab Inicio es placeholder desde la T005 y hoy muestra la lista plana que construyó la T008. Esta tarea lo vuelve la pantalla de bienvenida real, la última clonada de MoneyLover.
- La referencia visual son las capturas de Inicio de MoneyLover que entregó el dueño. El diseño exacto que se sigue son los dos modelos en Assets/inicio/ del repo kodigo-grupo-12/.github (PR #20, mergeado): modelo-pantalla-inicio.png y modelo-pantalla-inicio-oculto.png. Si el modelo y este texto chocan, manda el texto.
- El saldo, el gráfico y las filas dependen del listener de transacciones de la T006, de carteras y del mapa fijo de glifos/colores de la T007, del selector de cartera de la T009 y de la papelera/edición de la T008.
- DEPENDENCIA: esta tarea va DESPUÉS de la T008 y la T009 en la cola. Su ejecución espera a que ambas estén mergeadas en main (el spec se publica igual).
- La T008 ya no es la cara final de Inicio: esta tarea la REEMPLAZA, pero su comportamiento (tocar edita, papelera elimina con diálogo) sobrevive en las filas de Transacciones recientes.
- Inicio sigue siendo la pantalla al entrar tras el login (regla de la T005); no cambia el flujo de sesión.

MI INTENCIÓN (sin refinar)
- "esta es la pantalla de bienvenida o inicio cuando se entra a la página"
- "el ojito lo que hace es que oculta el saldo con ***** es por privacidad"
- "quitemos esa lupa por cuestion de tiempo" y sobre la campana: "eliminalo por motivo del tiempo"
- "remueve eso obviamente" (los banners de marketing del origen)
- "solo 5" (transacciones recientes)
- montos coloreados: "igual que money lover"
- papelera y edición en las filas: "si es fácil de implementar sí, sino solo listado" (se queda: es reutilizar lo de la T008)
- gráfico: "algo bonito"

REGLA
- No integra una librería nueva sin pasarla antes por el grill con el dueño.
- No inventa features fuera del modelo ni "mejoras" no pedidas.
- Sin writes directos a Firestore fuera del patrón del listener de la T006.
- PR con secciones Summary, Evidence y Merge Danger; commits de persona, sin firmas de agentes ni herramientas (el coautor humano del pie sí va).

QUEDA DECIDIDO (del grill con Luis, 2026-11-25)
1. El tab Inicio se vuelve la pantalla real del modelo modelo-pantalla-inicio.png y reemplaza la lista plana de la T008.
2. Header: saldo real grande a la izquierda con el ojito a su derecha y "Balance total" debajo. SIN lupa y SIN campana. El saldo es el saldo REAL de hoy (suma de las carteras incluidas; con el listener de carteras y transacciones; nunca guardado). Formato USD con dos decimales.
3. OJITO: alterna mostrar los montos u ocultarlos con ***** por privacidad en TODO el Inicio: el saldo del header, los saldos de Mis carteras, el total del gráfico y los montos de Transacciones recientes. El estado es local de sesión: no se persiste en Firestore ni en el esquema. Modelo del estado oculto: modelo-pantalla-inicio-oculto.png.
4. Tarjeta "Mis carteras" con "Ver todo" que navega a la pantalla Mis carteras de Cuenta (T007). Filas: una por cartera con su icono, nombre y saldo.
5. Sección "Reportar este mes" con "Ver informes" que lanza el toast global "En desarrollo": NO hay pantalla de informes y no se construye en esta pasada.
6. Tarjeta del gráfico: toggle segmentado Semana/Mes con Semana por defecto. Muestra "$ X Total gastado esta semana" (o "este mes") y la pastilla del porcentaje contra el período anterior (sin datos previos, − 0%). Debajo, barras de gasto por día: 7 en Semana, por día del mes en Mes. Vacío: "$ 0" y el texto "Introduzca las transacciones para ver el informe" como en el modelo. El gráfico se dibuja con lo que ya hay (Views o SVG); si hiciera falta una librería, va al grill primero.
7. Sección "Mayor gasto" con "Ver detalles" que lanza el toast global "En desarrollo". Tarjeta con toggle Semana/Mes (Mes por defecto, como el origen) y el TOP 3 de categorías por porcentaje del gasto del período: círculo con glifo y color del mapa fijo de la T007, nombre y porcentaje a la derecha en rojo. Sin chip "Muestra".
8. Sección "Transacciones recientes" con "Ver todo" que cambia al tab Transacciones (T009). Las 5 transacciones más recientes, la más nueva primero. Fila: círculo con glifo y color de la categoría (mapa T007), título = nombre de la categoría, subtítulo = fecha de la transacción, monto coloreado como MoneyLover: ingresos en AZUL, gastos en ROJO.
9. Las filas de recientes mantienen la T008: tocar la fila abre la edición (el modal de T006/T008 precargado) y la papelera verde elimina con su diálogo "¿Eliminar transacción?". El historial completo vive en el tab Transacciones.
10. Fuera de esta tarea: lupa, campana/notificaciones, los banners de marketing del origen (prueba activa y −50%), el chip "Muestra", el tab Presupuestos, informes reales y detalle por categoría.
11. "Ver todo" de carteras navega a Cuenta; "Ver informes" y "Ver detalles" son toast; "Ver todo" de recientes cambia de tab. Ningún enlace nuevo inventa pantalla.

ALCANCE DE ESTA SESIÓN (spec)
- Issues #78 (pantalla + header + gráfico), #79 (Mayor gasto) y #80 (Transacciones recientes) del monorepo, cerrados desde el PR.
- ADR si aplica (el ojito y los cálculos del gráfico).
- Modelos ya publicados en Assets/inicio/ (no se vuelven a generar).
- Verificación en Expo Go con las semillas reales; PR listo para el dueño, que hace el merge.

SKILLS
- Activar primero: grill-with-docs
- De Code With Beto: cwb-mobile-ui, theming
- NO usar en esta tarea: cwb-local-first, cwb-ship-coach, cwb-app-launch, cwb-onboarding, cwb-app-icon, cwb-local-build, implement, tdd

SKILLS DE CODE WITH BETO
- cwb-mobile-ui: anatomía de la pantalla del modelo (header, Mis carteras, gráfico, Mayor gasto, recientes) con los toggles segmentados reutilizables y estados vacío y oculto.
- theming: colores y espaciado con tokens (azul/rojo de montos reutilizando los de la T009); nada de valores crudos fuera del theme.

PASOS
1. Lee los dos modelos y los issues #78, #79 y #80 antes de escribir código. Hecho cuando: entiendes la anatomía, el ojito y qué queda fuera.
2. Publica el spec del grill (si algo del modelo se vuelve imposible, para y pregunta, no improvises). Hecho cuando: las decisiones de este prompt están reflejadas en los issues o en el ADR.
3. Implementa header + ojito + Mis carteras (issue #78). Hecho cuando: saldo real, ojito que alterna montos ↔ ***** en toda la pantalla, Ver todo navega a Mis carteras de Cuenta.
4. Implementa el gráfico y Mayor gasto (issues #78 y #79). Hecho cuando: toggle Semana/Mes en ambas tarjetas, barras por día, pastilla de porcentaje contra el período anterior, top 3 de categorías con glifo/color/porcentaje, y los estados vacío del modelo.
5. Implementa Transacciones recientes (issue #80). Hecho cuando: 5 filas más recientes con glifo, categoría, fecha y monto coloreado; tocar edita y la papelera elimina como en la T008; Ver todo cambia al tab Transacciones.
6. Verifica en Expo Go con las semillas reales (hoy $515.01 en Balance total; Semana $0 con estado vacío; Mes con Facturas y servicios 76%, Comida y bebida 12%, Transporte 12%; recientes: 5 filas con Salario $600.00 en azul) y levanta el PR. Hecho cuando: el PR tiene Summary, Evidence (capturas vs modelos) y Merge Danger.

FIRMA Y ATRIBUCIÓN
- Commits de persona: sin Co-authored-by de agentes ni herramientas, sin "Made with Cursor".
- COAUTORA de esta tarea: Katherine. TODOS los commits de la T010 llevan al final del mensaje:
  Co-authored-by: KathyArriaza <82059936+KathyArriaza@users.noreply.github.com>
