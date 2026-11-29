# API de Cuéntame (FastAPI)

Servicio REST que expone el libro de transacciones que la app guarda en Firestore. La app móvil sigue siendo Expo; este servicio lee y escribe la misma colección `transacciones`.

## Qué expone

| Método y ruta | Qué hace |
| :--- | :--- |
| `GET /salud` | Comprobación de vida. |
| `GET /transacciones` | Lista el libro. Filtros: `tipo` (`gasto` o `ingreso`), `desde` y `hasta` (fechas ISO). |
| `POST /transacciones` | Anota un movimiento. Rechaza monto `0` o negativo y tipos que no sean `gasto`/`ingreso`. |
| `GET /transacciones/{id}` | Un movimiento por su identificador. |
| `DELETE /transacciones/{id}` | Lo borra del libro. |
| `GET /resumen` | Saldo calculado al vuelo (ingresos menos gastos), más el total por categoría. El saldo nunca se persiste. |

Las reglas del dominio son las del PRD: monto en dólares siempre mayor que cero, el lado lo dice `tipo`, la fecha es obligatoria.

## Cómo correrla

```bash
cd services/api
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.principal:app --reload
```

Sin credenciales corre con un libro en memoria con semillas de demo (las mismas reglas de ADR-0010). Para leer el proyecto real:

```bash
export CUENTAME_PROYECTO_FIREBASE=kodigo-grupo12
export CUENTAME_API_KEY_FIREBASE=<clave web del proyecto>
```

## Pruebas

```bash
pytest tests/ -v
```

Las pruebas corren sobre un repositorio en memoria: no tocan Firestore ni necesitan credenciales. La conexión real va por el REST v1 de Firestore con la clave del proyecto.
