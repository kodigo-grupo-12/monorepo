"""Pruebas de la API sobre un repositorio en memoria.

El repositorio de memoria lleva semillas de demo (ADR-0010), así que cada
caso parte de un libro conocido.
"""

from datetime import date
from decimal import Decimal

from fastapi.testclient import TestClient

from app.modelos import TransaccionEntrada
from app.principal import create_app
from app.repositorio import RepositorioMemoria


def cliente_con_libro():
    repo = RepositorioMemoria()
    repo.crear(TransaccionEntrada(tipo="gasto", monto=Decimal("48.19"), fecha=date(2026, 11, 24), categoria="Facturas y servicios"))
    repo.crear(TransaccionEntrada(tipo="gasto", monto=Decimal("10"), fecha=date(2026, 11, 23), categoria="Comida y bebida"))
    repo.crear(TransaccionEntrada(tipo="ingreso", monto=Decimal("2309.55"), fecha=date(2026, 11, 1), categoria="Salario"))
    return TestClient(create_app(repo)), repo


def test_salud_responde_ok():
    cliente, _ = cliente_con_libro()
    assert cliente.get("/salud").json() == {"estado": "ok"}


def test_listar_devuelve_el_libro_ordenado_por_fecha_descendente():
    cliente, _ = cliente_con_libro()
    cuerpo = cliente.get("/transacciones").json()
    assert [t["fecha"] for t in cuerpo] == ["2026-11-24", "2026-11-23", "2026-11-01"]
    assert len(cuerpo) == 3


def test_filtro_por_tipo_solo_trae_ese_lado():
    cliente, _ = cliente_con_libro()
    gastos = cliente.get("/transacciones", params={"tipo": "gasto"}).json()
    assert all(t["tipo"] == "gasto" for t in gastos) and len(gastos) == 2
    ingresos = cliente.get("/transacciones", params={"tipo": "ingreso"}).json()
    assert [Decimal(str(m)) for m in t2] == [Decimal("2309.55")] if False else [t["monto"] for t in ingresos] == ["2309.55"]


def test_filtro_por_rango_de_fechas():
    cliente, _ = cliente_con_libro()
    cuerpo = cliente.get("/transacciones", params={"desde": "2026-11-23", "hasta": "2026-11-24"}).json()
    assert len(cuerpo) == 2


def test_crear_un_movimiento_lo_devuelve_con_id():
    cliente, repo = cliente_con_libro()
    respuesta = cliente.post("/transacciones", json={"tipo": "gasto", "monto": "12.50", "fecha": "2026-11-25", "categoria": "Transporte"})
    assert respuesta.status_code == 201
    assert respuesta.json()["id"] == "t4"
    assert repo.obtener("t4").monto == Decimal("12.50")


def test_monto_cero_o_negativo_no_se_guarda():
    cliente, _ = cliente_con_libro()
    assert cliente.post("/transacciones", json={"tipo": "gasto", "monto": "0", "fecha": "2026-11-25"}).status_code == 422
    assert cliente.post("/transacciones", json={"tipo": "gasto", "monto": "-5", "fecha": "2026-11-25"}).status_code == 422


def test_tipo_invalido_se_rechaza():
    cliente, _ = cliente_con_libro()
    assert cliente.post("/transacciones", json={"tipo": "transferencia", "monto": "5", "fecha": "2026-11-25"}).status_code == 422


def test_fecha_es_obligatoria():
    cliente, _ = cliente_con_libro()
    assert cliente.post("/transacciones", json={"tipo": "gasto", "monto": "5"}).status_code == 422


def test_obtener_un_movimiento_inexistente_da_404():
    cliente, _ = cliente_con_libro()
    assert cliente.get("/transacciones/no-existe").status_code == 404


def test_borrar_cambia_el_libro():
    cliente, repo = cliente_con_libro()
    assert cliente.delete("/transacciones/t1").status_code == 204
    assert repo.obtener("t1") is None
    assert cliente.delete("/transacciones/t1").status_code == 404


def test_resumen_calcula_el_saldo_al_mostrarlo():
    cliente, _ = cliente_con_libro()
    resumen = cliente.get("/resumen").json()
    assert Decimal(str(resumen["ingresos"])) == Decimal("2309.55")
    assert Decimal(str(resumen["gastos"])) == Decimal("58.19")
    assert Decimal(str(resumen["saldo"])) == Decimal("2251.36")
    assert resumen["por_categoria"]["Salario"] == "2309.55"
