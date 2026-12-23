from fastapi.testclient import TestClient

from main import app

cliente = TestClient(app)


def test_registrar_llegada_al_almacen():
    respuesta = cliente.post("/envios/LIM-48213/eventos", json={"estado": "En almacén"})
    assert respuesta.status_code == 201
    envio = respuesta.json()
    assert envio["estado"] == "En almacén"
    assert envio["historial"][-1]["estado"] == "En almacén"
    assert envio["historial"][-1]["fecha"]


def test_evento_de_envio_inexistente_devuelve_404():
    respuesta = cliente.post("/envios/LIM-99999/eventos", json={"estado": "En almacén"})
    assert respuesta.status_code == 404
    assert cliente.get("/envios/LIM-99999").status_code == 404