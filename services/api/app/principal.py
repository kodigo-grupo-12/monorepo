"""Puntos de entrada de la API de Cuéntame.

La API es de apoyo a la entrega: expone el libro que la app guarda en
Firestore. Respeta las reglas del PRD: monto siempre mayor que cero, el saldo
se calcula al mostrarlo y nunca se guarda.
"""

from __future__ import annotations

from collections import defaultdict
from datetime import date
from decimal import Decimal
from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, Query, Response

from .modelos import Resumen, Transaccion, TransaccionEntrada
from .repositorio import RepositorioTransacciones, construir_repositorio


def create_app(repositorio: Optional[RepositorioTransacciones] = None) -> FastAPI:
    app = FastAPI(
        title="API de Cuéntame",
        description="Libro de ingresos y gastos del Grupo 12 (Kodigo, AI For Devs Jr. 5).",
        version="1.0.0",
    )
    if repositorio is None:
        repositorio = construir_repositorio()
    app.state.repositorio = repositorio

    def repo_actual() -> RepositorioTransacciones:
        return app.state.repositorio

    @app.get("/salud", tags=["sistema"])
    def salud() -> dict[str, str]:
        return {"estado": "ok"}

    @app.get("/transacciones", response_model=list[Transaccion], tags=["libro"])
    def listar(
        tipo: Optional[str] = Query(default=None, pattern="^(gasto|ingreso)$"),
        desde: Optional[date] = None,
        hasta: Optional[date] = None,
        repo: RepositorioTransacciones = Depends(repo_actual),
    ) -> list[Transaccion]:
        return repo.listar(tipo=tipo, desde=desde, hasta=hasta)

    @app.post("/transacciones", response_model=Transaccion, status_code=201, tags=["libro"])
    def crear(
        entrada: TransaccionEntrada,
        repo: RepositorioTransacciones = Depends(repo_actual),
    ) -> Transaccion:
        return repo.crear(entrada)

    @app.get("/transacciones/{id_transaccion}", response_model=Transaccion, tags=["libro"])
    def obtener(
        id_transaccion: str,
        repo: RepositorioTransacciones = Depends(repo_actual),
    ) -> Transaccion:
        hallada = repo.obtener(id_transaccion)
        if hallada is None:
            raise HTTPException(status_code=404, detail="No existe ese movimiento.")
        return hallada

    @app.delete("/transacciones/{id_transaccion}", status_code=204, tags=["libro"])
    def borrar(
        id_transaccion: str,
        repo: RepositorioTransacciones = Depends(repo_actual),
    ) -> Response:
        if not repo.borrar(id_transaccion):
            raise HTTPException(status_code=404, detail="No existe ese movimiento.")
        return Response(status_code=204)

    @app.get("/resumen", response_model=Resumen, tags=["libro"])
    def resumen(
        repo: RepositorioTransacciones = Depends(repo_actual),
    ) -> Resumen:
        """Saldo y totales calculados al vuelo: ingresos menos gastos."""
        movimientos = repo.listar(tipo=None, desde=None, hasta=None)
        ingresos = sum((t.monto for t in movimientos if t.tipo == "ingreso"), Decimal("0"))
        gastos = sum((t.monto for t in movimientos if t.tipo == "gasto"), Decimal("0"))
        por_categoria: dict[str, Decimal] = defaultdict(Decimal)
        for t in movimientos:
            if t.categoria:
                por_categoria[t.categoria] += t.monto
        return Resumen(
            ingresos=ingresos,
            gastos=gastos,
            saldo=ingresos - gastos,
            por_categoria=dict(sorted(por_categoria.items(), key=lambda par: -par[1])),
        )

    return app


app = create_app()
