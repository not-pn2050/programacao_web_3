from sqlalchemy import Column, Integer, String

from ..database import Base


class Camisa(Base):

    """A TABELA. Nao confunda com os schemas: aquilo atravessa a
    fronteira da API, isto vira linha no banco.
    """
    __tablename__ = 'camisas'

    id = Column(Integer, primary_key=True, index=True)
    time = Column(String(70), nullable=False)
    temporada = Column(String(10), nullable=False)
    cor = Column(String(20), nullable=False)
    descricao = Column(String(500), nullable=False, default="")
    # A tabela de pedidos ainda nao existe. Quando existir, esta coluna ganha
    # o ForeignKey("pedidos.id") e o relationship com o Pedido.
    camisa_pedido_id = Column(Integer, nullable=True)
