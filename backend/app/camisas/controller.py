from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..seguranca import get_current_user
from . import service
from .schemas import CamisaAtualizar, CamisaCriar, CamisaPublico


# A dependencia no router protege TODAS as rotas: sem token, 401.
router = APIRouter(
    prefix="/camisas",
    tags=["camisas"],
    dependencies=[Depends(get_current_user)],
)


@router.get("/", response_model=list[CamisaPublico])
def listar(
    time: str | None = None,
    temporada: str | None = None,
    cor: str | None = None,
    descricao: str | None = None,
    db: Session = Depends(get_db),
):
    return service.listar(db, time, temporada, cor, descricao)


@router.post("/", response_model=CamisaPublico, status_code=201)
def criar(dados: CamisaCriar, db: Session = Depends(get_db)):
    return service.criar(db, dados.model_dump())


@router.get("/{camisa_id}", response_model=CamisaPublico)
def buscar(camisa_id: int, db: Session = Depends(get_db)):
    return service.buscar(db, camisa_id)


@router.patch("/{camisa_id}", response_model=CamisaPublico)
def atualizar(camisa_id: int, dados: CamisaAtualizar, db: Session = Depends(get_db)):
    return service.atualizar(db, camisa_id, dados.model_dump(exclude_unset=True))


@router.delete("/{camisa_id}", status_code=204)
def apagar(camisa_id: int, db: Session = Depends(get_db)):
    service.apagar(db, camisa_id)
