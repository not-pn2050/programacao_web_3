import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()

URL = os.environ["DATABASE_URL"]

# O Render entrega "postgres://..." ou "postgresql://...". Sem o driver no nome,
# o SQLAlchemy procura o psycopg2; o instalado e o psycopg (versao 3).
for prefixo in ("postgres://", "postgresql://"):
    if URL.startswith(prefixo):
        URL = "postgresql+psycopg://" + URL[len(prefixo):]
        break

ARGS = {"check_same_thread": False} if URL.startswith("sqlite") else {} 

engine = create_engine(URL, connect_args=ARGS)
SessionLocal = sessionmaker(bind=engine, autoflush=False)

class Base(DeclarativeBase):
    """Todas as tabelas herdam daqui. E assim que o SQLAlchemy     
    descobre quais existem."""


def get_db():
    db= SessionLocal()
    try:
        yield db
    finally:
        db.close()

