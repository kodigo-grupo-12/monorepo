"""Modelos de la API. Reflejan el documento de Firestore de la app.

La colección `transacciones` guarda {tipo, monto, nota, fecha, cuenta, imagen?}
(ver ADR-0009 y las semillas de demo). Las reglas del dominio viven aquí y en
`reglas.py`: el monto va en dólares y es siempre mayor que cero, y el lado
(ingreso o gasto) no va en el número.
"""

from datetime import date
from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, Field

TipoTransaccion = Literal["gasto", "ingreso"]


class TransaccionEntrada(BaseModel):
    """Lo que envía un cliente para anotar un movimiento."""

    tipo: TipoTransaccion
    monto: Decimal = Field(gt=0, description="Monto en USD, siempre mayor que cero.")
    nota: Optional[str] = None
    fecha: date
    categoria: Optional[str] = None
    cuenta: str = "demo"
    imagen: Optional[str] = None


class Transaccion(TransaccionEntrada):
    """Un movimiento ya guardado, con su identificador."""

    id: str


class Resumen(BaseModel):
    """El saldo se calcula al mostrarlo; nunca se persiste."""

    ingresos: Decimal
    gastos: Decimal
    saldo: Decimal
    por_categoria: dict[str, Decimal]
