from . import repository
from .erros import (
    NomeJaCadastrado,
    CamisaVendida,
    CamisaNaoEncontrada,
)


def _frase_repetida(time, temporada, cor):
    return f"Ja existe uma camisa do {time} na temporada {temporada} com a cor {cor}"


def listar(db, time=None, temporada=None, cor=None, descricao=None):
    return repository.listar(db, time, temporada, cor, descricao)


def buscar(db, camisa_id):
    camisa = repository.buscar(db, camisa_id)
    if camisa is None:
        raise CamisaNaoEncontrada(f"Camisa {camisa_id} nao esta no catalogo")
    return camisa


def criar(db, dados):
    # RN01: a mesma camisa (time + temporada + cor) nao entra duas vezes.
    if repository.buscar_igual(db, dados["time"], dados["temporada"], dados["cor"]):
        raise NomeJaCadastrado(
            _frase_repetida(dados["time"], dados["temporada"], dados["cor"])
        )
    return repository.criar(db, dados)


def atualizar(db, camisa_id, mudancas):
    camisa = buscar(db, camisa_id)

    # Como fica a camisa depois da edicao: o que mudou, ou o que ja era.
    time = mudancas.get("time", camisa.time)
    temporada = mudancas.get("temporada", camisa.temporada)
    cor = mudancas.get("cor", camisa.cor)

    # RN01 tambem vale na edicao: nao pode virar copia de outra camisa.
    igual = repository.buscar_igual(db, time, temporada, cor)
    if igual is not None and igual.id != camisa.id:
        raise NomeJaCadastrado(_frase_repetida(time, temporada, cor))

    return repository.atualizar(db, camisa, mudancas)


def apagar(db, camisa_id):
    camisa = buscar(db, camisa_id)
    # RN03: camisa que ja esta num pedido nao sai do catalogo.
    if camisa.camisa_pedido_id is not None:
        raise CamisaVendida(f"Camisa {camisa_id} esta em um pedido")
    repository.apagar(db, camisa)
