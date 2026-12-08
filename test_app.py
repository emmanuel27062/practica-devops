
from app import app

def test_inicio():
    cliente = app.test_client()
    respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert b"Hola Mundo" in respuesta.data
    assert b"Python y Flask" in respuesta.data
