import copy

import pytest
from fastapi.testclient import TestClient

import main
from main import app

cliente = TestClient(app)


@pytest.fixture(autouse=True)
def restaurar_envios():
    copia = copy.deepcopy(main.ENVIOS)
    yield
    main.ENVIOS.clear()
    main.ENVIOS.update(copia)


def test_llegada_al_almacen_actualiza_estado_e_historial():
    respuesta = cliente.post("/envios/LIM-48213/eventos", json={"estado": "En almacén"})
    assert respuesta.status_code == 201

    envio = cliente.get("/envios/LIM-48213").json()
    assert envio["estado"] == "En almacén"
    ultimo = envio["historial"][-1]
    assert ultimo["estado"] == "En almacén"
    assert ultimo["fecha"]


def test_evento_para_envio_inexistente_devuelve_404_y_no_lo_crea():
    respuesta = cliente.post("/envios/LIM-99999/eventos", json={"estado": "En almacén"})
    assert respuesta.status_code == 404
    assert "LIM-99999" not in main.ENVIOS
    assert cliente.get("/envios/LIM-99999").status_code == 404
