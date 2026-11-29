"""Acceso al libro: un protocolo y dos implementaciones.

La real lee la colección `transacciones` de Firestore por su REST v1 con la
clave del proyecto (la misma colección que usa la app, ver ADR-0017 y las
semillas de ADR-0010). La de memoria sirve para las pruebas y para correr la
API sin credenciales.
"""

from __future__ import annotations

import os
from datetime import date, datetime, timezone
from decimal import Decimal
from typing import Any, Optional, Protocol

import httpx

from .modelos import Transaccion, TransaccionEntrada

_COLECCION = "transacciones"


def _a_decimal(valor: Any) -> Decimal:
    """Firestore trae el monto como doubleValue o integerValue."""
    if "doubleValue" in valor:
        return Decimal(str(valor["doubleValue"]))
    if "integerValue" in valor:
        return Decimal(valor["integerValue"])
    raise ValueError(f"Monto no numérico: {valor}")


def _a_fecha(valor: Any) -> date:
    """La fecha puede venir como texto ISO o como timestamp de Firestore."""
    if "timestampValue" in valor:
        return datetime.fromisoformat(valor["timestampValue"].replace("Z", "+00:00")).date()
    if "stringValue" in valor:
        return date.fromisoformat(valor["stringValue"][:10])
    raise ValueError(f"Fecha ilegible: {valor}")


def _a_texto(valor: Any) -> Optional[str]:
    return valor.get("stringValue") if "stringValue" in valor else None


class RepositorioTransacciones(Protocol):
    def listar(self, tipo: Optional[str], desde: Optional[date], hasta: Optional[date]) -> list[Transaccion]: ...
    def obtener(self, id: str) -> Optional[Transaccion]: ...
    def crear(self, entrada: TransaccionEntrada) -> Transaccion: ...
    def borrar(self, id: str) -> bool: ...


class RepositorioMemoria:
    """Libro en memoria con semillas de demo, para pruebas y desarrollo."""

    def __init__(self) -> None:
        self._datos: dict[str, Transaccion] = {}
        self._ultimo = 0

    def listar(self, tipo=None, desde=None, hasta=None) -> list[Transaccion]:
        salidas = list(self._datos.values())
        if tipo:
            salidas = [t for t in salidas if t.tipo == tipo]
        if desde:
            salidas = [t for t in salidas if t.fecha >= desde]
        if hasta:
            salidas = [t for t in salidas if t.fecha <= hasta]
        return sorted(salidas, key=lambda t: (t.fecha, t.id), reverse=True)

    def obtener(self, id: str) -> Optional[Transaccion]:
        return self._datos.get(id)

    def crear(self, entrada: TransaccionEntrada) -> Transaccion:
        self._ultimo += 1
        guardada = Transaccion(id=f"t{self._ultimo}", **entrada.model_dump())
        self._datos[guardada.id] = guardada
        return guardada

    def borrar(self, id: str) -> bool:
        return self._datos.pop(id, None) is not None


class RepositorioFirestore:
    """Lee y escribe la colección `transacciones` del proyecto vía REST v1."""

    def __init__(self, proyecto: str, api_key: str, cliente: Optional[httpx.Client] = None) -> None:
        self._base = (
            f"https://firestore.googleapis.com/v1/projects/{proyecto}"
            f"/databases/(default)/documents/{_COLECCION}"
        )
        self._params = {"key": api_key}
        self._cliente = cliente or httpx.Client(timeout=15)

    def _a_transaccion(self, doc: dict[str, Any]) -> Transaccion:
        campos = doc["fields"]
        return Transaccion(
            id=doc["name"].rsplit("/", 1)[-1],
            tipo=campos["tipo"]["stringValue"],
            monto=_a_decimal(campos["monto"]),
            nota=_a_texto(campos.get("nota", {})),
            fecha=_a_fecha(campos["fecha"]),
            categoria=_a_texto(campos.get("categoria", {})),
            cuenta=campos.get("cuenta", {}).get("stringValue", "demo"),
            imagen=_a_texto(campos.get("imagen", {})),
        )

    def listar(self, tipo=None, desde=None, hasta=None) -> list[Transaccion]:
        respuesta = self._cliente.get(self._base, params={**self._params, "pageSize": 300})
        respuesta.raise_for_status()
        halladas = [self._a_transaccion(d) for d in respuesta.json().get("documents", [])]
        if tipo:
            halladas = [t for t in halladas if t.tipo == tipo]
        if desde:
            halladas = [t for t in halladas if t.fecha >= desde]
        if hasta:
            halladas = [t for t in halladas if t.fecha <= hasta]
        return sorted(halladas, key=lambda t: (t.fecha, t.id), reverse=True)

    def obtener(self, id: str) -> Optional[Transaccion]:
        respuesta = self._cliente.get(f"{self._base}/{id}", params=self._params)
        if respuesta.status_code == 404:
            return None
        respuesta.raise_for_status()
        return self._a_transaccion(respuesta.json())

    def crear(self, entrada: TransaccionEntrada) -> Transaccion:
        cuerpo = {"fields": entrada_a_firestore(entrada)}
        respuesta = self._cliente.post(self._base, params=self._params, json=cuerpo)
        respuesta.raise_for_status()
        return self._a_transaccion(respuesta.json())

    def borrar(self, id: str) -> bool:
        respuesta = self._cliente.delete(f"{self._base}/{id}", params=self._params)
        if respuesta.status_code == 404:
            return False
        respuesta.raise_for_status()
        return True


def entrada_a_firestore(entrada: TransaccionEntrada) -> dict[str, Any]:
    """Un modelo Pydantic a los campos tipados que Firestore espera."""
    campos: dict[str, Any] = {
        "tipo": {"stringValue": entrada.tipo},
        "monto": {"doubleValue": float(entrada.monto)},
        "fecha": {"stringValue": entrada.fecha.isoformat()},
        "cuenta": {"stringValue": entrada.cuenta},
    }
    if entrada.nota is not None:
        campos["nota"] = {"stringValue": entrada.nota}
    if entrada.categoria is not None:
        campos["categoria"] = {"stringValue": entrada.categoria}
    if entrada.imagen is not None:
        campos["imagen"] = {"stringValue": entrada.imagen}
    return campos


def construir_repositorio() -> RepositorioTransacciones:
    """Firestore si hay credenciales; memoria con semillas si no las hay."""
    proyecto = os.environ.get("CUENTAME_PROYECTO_FIREBASE")
    api_key = os.environ.get("CUENTAME_API_KEY_FIREBASE")
    if proyecto and api_key:
        return RepositorioFirestore(proyecto, api_key)
    return RepositorioMemoria()
