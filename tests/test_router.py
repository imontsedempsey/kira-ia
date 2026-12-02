"""Router: mensajes sin contenido («y», «que», «ok») se responden sin buscar ni llamar al LLM."""

import pytest

from backend.agent.nodes import router as rt
from backend.agent.state import EstadoAgente


@pytest.fixture(autouse=True)
def sin_indice(monkeypatch):
    def detectar(texto, max_juegos=4, tolerar_errores=False):
        return [{"nombre": "Elden Ring", "appid": None}] if "elden" in texto.lower() else []
    monkeypatch.setattr(rt, "detectar_juegos_en_texto", detectar)
    monkeypatch.setattr(rt, "obtener_imagenes_para_respuesta", lambda juego: [])


@pytest.mark.parametrize("mensaje", ["y", "que", "y que", "Y?", "¿qué?", "ok", "mmm", "?", "jaja", "pero"])
def test_palabras_sueltas_no_siguen_al_llm(mensaje):
    e = rt.router(EstadoAgente(mensaje=mensaje))
    assert e.aclaracion is True and e.respuesta and e.opciones


@pytest.mark.parametrize("mensaje", ["y los requisitos?", "juegos de terror", "dark souls 3", "que nota tiene", "y el 2?"])
def test_preguntas_con_contenido_siguen_el_flujo(mensaje):
    assert rt.es_mensaje_sin_contenido(mensaje) is False


def test_y_despues_de_hablar_de_un_juego_ofrece_opciones_de_ese_juego():
    historial = [{"mensaje": "requisitos de Elden Ring", "respuesta": "Necesitas 12 GB de RAM."}]
    e = rt.router(EstadoAgente(mensaje="y?", historial=historial))
    assert "Elden Ring" in e.respuesta
    assert any("Elden Ring" in o["mensaje"] for o in e.opciones)


def test_saludo_y_gracias():
    assert "Hola" in rt.router(EstadoAgente(mensaje="hola", perfil={"nombre": "Cony"})).respuesta
    assert "De nada" in rt.router(EstadoAgente(mensaje="gracias")).respuesta
