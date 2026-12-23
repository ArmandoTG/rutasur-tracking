from fastapi.testclient import TestClient

from main import app

cliente = TestClient(app)


def test_codigo_en_minusculas_encuentra_el_envio():
    respuesta = cliente.get("/envios/lim-48213")
    assert respuesta.status_code == 200
    assert respuesta.json()["codigo"] == "LIM-48213"


def test_codigo_con_formato_invalido_devuelve_400():
    respuesta = cliente.get("/envios/12345")
    assert respuesta.status_code == 400
    assert "LIM-48213" in respuesta.json()["detail"]