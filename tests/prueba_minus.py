def normalizar_codigo_envio(codigo: str) -> str:
    """Limpia espacios y pasa el código de envío a mayúsculassss."""
    return codigo.strip().upper()


def test_normalizar_codigo_con_espacios_y_minusculas():
    resultado = normalizar_codigo_envio("  tru-20931  ")
    assert resultado == "TRU-20931"


def test_normalizar_codigo_vacio():
    assert normalizar_codigo_envio("   ") == ""