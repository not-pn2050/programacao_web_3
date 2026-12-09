from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

import os

from .camisas import controller as camisas_controller
from .camisas.erros import ErroDeCamisa, CamisaNaoEncontrada
from .usuarios import controller as usuarios_controller
from .usuarios.erros import ErroDeusuario, CredenciaisInvalidas

# As tabelas sao criadas pelas migracoes do Alembic: alembic upgrade head

app = FastAPI(title="API do Meu Projeto", version="0.1.0")
app.include_router(usuarios_controller.router)
app.include_router(camisas_controller.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("ENDERECO_DO_APP", "")],
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(ErroDeCamisa)
def traduzir_recusa(request: Request, erro: ErroDeCamisa):
    codigo = 404 if isinstance(erro, CamisaNaoEncontrada) else 409
    return JSONResponse(status_code=codigo, content={"detail": str(erro)})


@app.exception_handler(ErroDeusuario)
def traduzir_recusa_de_usuario(request: Request, erro: ErroDeusuario):
    if isinstance(erro, CredenciaisInvalidas):
        return JSONResponse(
            status_code=401,
            content={"detail": str(erro)},
            headers={"WWW-Authenticate": "Bearer"},
        )
    return JSONResponse(status_code=409, content={"detail": str(erro)})
