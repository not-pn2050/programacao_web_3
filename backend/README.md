### backend -> rodando localmente

## passo a passo

# 1 baixar o projeto

```bash
git clone https://github.com/not-pn2050/programacao_web_3.git
cd programacao_web_3
```
# instalar dependencias

```bash
cd backend
poetry install --no-root
```

```env
DATABASE_URL=sqlite:///./camisas.db
SECRET_KEY=troque-por-uma-frase-longa-e-aleatoria-com-32-caracteres-ou-mais
```
# criar as tabelas

```bash
poetry run alembic upgrade head
```
# rodar a API

```bash
poetry run uvicorn app.main:app --reload
```
A API fica em http://127.0.0.1:8000 e a documentação interativa (Swagger) em **http://127.0.0.1:8000/docs**.