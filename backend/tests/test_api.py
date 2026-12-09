"""Testes de ponta a ponta: a API de verdade, com um banco SQLite temporario.

Rode com: poetry run pytest
"""
import os
import tempfile

os.environ.setdefault("SECRET_KEY", "chave-so-para-os-testes-com-32-bytes-ou-mais")
os.environ["DATABASE_URL"] = "sqlite:///" + os.path.join(tempfile.mkdtemp(), "teste.db")

from alembic import command  # noqa: E402
from alembic.config import Config  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402

# O banco de teste nasce do mesmo jeito que o de producao: pelas migracoes.
_PASTA_BACKEND = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
command.upgrade(Config(os.path.join(_PASTA_BACKEND, "alembic.ini")), "head")

cliente = TestClient(app)


def _token(email="ana@camisas.com", senha="segredo123"):
    cliente.post("/usuarios/", json={"nome": "Ana", "email": email, "senha": senha})
    resposta = cliente.post("/usuarios/login", data={"username": email, "password": senha})
    assert resposta.status_code == 200, resposta.text
    return {"Authorization": f"Bearer {resposta.json()['access_token']}"}


def test_cadastro_login_e_eu():
    resposta = cliente.post(
        "/usuarios/", json={"nome": "Bia", "email": "bia@camisas.com", "senha": "segredo456"}
    )
    assert resposta.status_code == 201
    assert "senha" not in resposta.json() and "senha_hash" not in resposta.json()

    repetido = cliente.post(
        "/usuarios/", json={"nome": "Bia", "email": "bia@camisas.com", "senha": "segredo456"}
    )
    assert repetido.status_code == 409

    errado = cliente.post(
        "/usuarios/login", data={"username": "bia@camisas.com", "password": "errada"}
    )
    assert errado.status_code == 401

    cabecalho = _token("bia@camisas.com", "segredo456")
    eu = cliente.get("/usuarios/eu", headers=cabecalho)
    assert eu.status_code == 200
    assert eu.json()["email"] == "bia@camisas.com"


def test_camisas_sem_token_recusa():
    assert cliente.get("/camisas/").status_code == 401


def test_crud_completo_de_camisas():
    cabecalho = _token()
    nova = {"time": "Palmeiras", "temporada": "2026", "cor": "verde", "descricao": "principal"}

    criada = cliente.post("/camisas/", json=nova, headers=cabecalho)
    assert criada.status_code == 201, criada.text
    camisa_id = criada.json()["id"]
    assert criada.json()["camisa_pedido_id"] is None

    repetida = cliente.post("/camisas/", json=nova, headers=cabecalho)
    assert repetida.status_code == 409

    outra_cor = cliente.post("/camisas/", json={**nova, "cor": "branca"}, headers=cabecalho)
    assert outra_cor.status_code == 201

    lista = cliente.get("/camisas/", params={"time": "palm"}, headers=cabecalho)
    assert lista.status_code == 200 and len(lista.json()) == 2
    assert len(cliente.get("/camisas/", params={"cor": "branca"}, headers=cabecalho).json()) == 1

    assert cliente.get(f"/camisas/{camisa_id}", headers=cabecalho).json()["time"] == "Palmeiras"

    editada = cliente.patch(f"/camisas/{camisa_id}", json={"temporada": "2025"}, headers=cabecalho)
    assert editada.status_code == 200 and editada.json()["temporada"] == "2025"

    vira_copia = cliente.patch(
        f"/camisas/{camisa_id}", json={"temporada": "2026", "cor": "branca"}, headers=cabecalho
    )
    assert vira_copia.status_code == 409

    invalida = cliente.post("/camisas/", json={**nova, "temporada": "abc"}, headers=cabecalho)
    assert invalida.status_code == 422

    assert cliente.delete(f"/camisas/{camisa_id}", headers=cabecalho).status_code == 204
    assert cliente.get(f"/camisas/{camisa_id}", headers=cabecalho).status_code == 404


def test_cors_libera_o_flutter_web_local():
    resposta = cliente.options(
        "/camisas/",
        headers={
            "Origin": "http://localhost:53123",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert resposta.headers.get("access-control-allow-origin") == "http://localhost:53123"
