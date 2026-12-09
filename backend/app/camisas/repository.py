from sqlalchemy.orm import Session

from .models import Camisa


def listar(
    db: Session,
    time: str | None = None,
    temporada: str | None = None,
    cor: str | None = None,
    descricao: str | None = None,
):
    consulta = db.query(Camisa)
    if time:
        consulta = consulta.filter(Camisa.time.ilike(f"%{time}%"))
    if temporada:
        consulta = consulta.filter(Camisa.temporada == temporada)
    if cor:
        consulta = consulta.filter(Camisa.cor.ilike(f"%{cor}%"))
    if descricao:
        consulta = consulta.filter(Camisa.descricao.ilike(f"%{descricao}%"))
    return consulta.order_by(Camisa.time).all()


def buscar(db: Session, camisa_id: int):
    return db.query(Camisa).filter(Camisa.id == camisa_id).first()


def buscar_igual(db: Session, time: str, temporada: str, cor: str):
    """A mesma camisa: mesmo time, mesma temporada e mesma cor."""
    return (
        db.query(Camisa)
        .filter(
            Camisa.time.ilike(time),
            Camisa.temporada == temporada,
            Camisa.cor.ilike(cor),
        )
        .first()
    )


def criar(db: Session, dados: dict):
    camisa = Camisa(**dados)
    db.add(camisa)
    db.commit()
    db.refresh(camisa)
    return camisa


def atualizar(db: Session, camisa: Camisa, mudancas: dict):
    for campo, valor in mudancas.items():
        setattr(camisa, campo, valor)
    db.commit()
    db.refresh(camisa)
    return camisa


def apagar(db: Session, camisa: Camisa):
    db.delete(camisa)
    db.commit()
