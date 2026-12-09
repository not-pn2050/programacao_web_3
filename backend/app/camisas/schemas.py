from pydantic import BaseModel, Field, field_validator, ConfigDict


def _valida_time(time: str) -> str:
    tamanho = len(time.strip())
    if tamanho < 2 or tamanho > 70:
        raise ValueError('o nome do time precisa ter entre 2 e 70 caracteres')
    return time.strip()


def _valida_temporada(temporada: str) -> str:
    if not temporada.strip().isdigit():
        raise ValueError('a temporada deve ter somente numeros')
    return temporada.strip()


class CamisaCriar(BaseModel):
    time: str
    temporada: str
    cor: str = Field(min_length=1, max_length=20)
    descricao: str = Field(default="", max_length=500)

    @field_validator("time")
    @classmethod
    def time_valido(cls, v):
        return _valida_time(v)

    @field_validator("temporada")
    @classmethod
    def temporada_valida(cls, v):
        return _valida_temporada(v)


class CamisaPublico(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    time: str
    temporada: str
    cor: str
    descricao: str
    camisa_pedido_id: int | None = None


class CamisaAtualizar(BaseModel):
    time: str | None = None
    temporada: str | None = None
    cor: str | None = Field(default=None, min_length=1, max_length=20)
    descricao: str | None = Field(default=None, max_length=500)

    @field_validator("time")
    @classmethod
    def time_valido(cls, v):
        return v if v is None else _valida_time(v)

    @field_validator("temporada")
    @classmethod
    def temporada_valida(cls, v):
        return v if v is None else _valida_temporada(v)
