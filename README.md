# Sistema de cadastro de camisas

- Tema do sistema: gestão de camisas
- Quem usa o sistema: o vendedor que realiza a compra de camisas
- Entidade principal (singular): camisa
- Campos da entidade (com tipo e se é obrigatório): time (String); temporada (String); cor (String); descricao (String);
- Relacionamento com o usuário: o usuário cadastra as camisas no sistema, realiza buscas, altera e exclui.
- Como o usuário vai buscar/filtrar: buscar a camisa pelo time;

## No ar
- o APP: https://programacao-web-3.onrender.com
- A API: https://camisa-api-2gzc.onrender.com/docs

## Como está no ar (Render)
São três serviços, criados nesta ordem, porque cada um precisa do endereço do anterior:

| A peça | No Render | Root Directory | As variáveis |
|---|---|---|---|
| O banco | Postgres (Free) | — | nenhuma |
| A API | Web Service, Language: Docker | `backend` | `DATABASE_URL` (o endereço interno do banco, com o começo trocado para `postgresql+psycopg://`), `SECRET_KEY` (Generate) e `ENDERECO_DO_APP` (o endereço do app, sem barra no fim) |
| O app | Static Site | `frontend` | `API_URL` (o endereço da API, sem barra no fim) |

- **A API** é construída pelo `backend/Dockerfile`: Python 3.14, os pacotes do Poetry sem os de teste e, ao ligar, `alembic upgrade head` (cria ou atualiza as tabelas) e o uvicorn na porta que o Render indica (`PORT`). O `backend/.dockerignore` deixa de fora da imagem o `.env`, os bancos locais e os testes.
- **O app** é construído com o Build Command `git clone https://github.com/flutter/flutter.git -b stable --depth 1 sdk && sdk/bin/flutter build web --dart-define=API_URL=$API_URL` e o Publish Directory `build/web`. O endereço da API vem do `--dart-define`: o `String.fromEnvironment('API_URL')` do `usuario_repository.dart`; sem ele, o app usa `http://127.0.0.1:8000`, como sempre.
- **O CORS**: a API aceita as portas do localhost e o endereço que estiver em `ENDERECO_DO_APP`. Na sua máquina essa variável não existe, e nada muda.
- **Nenhum segredo no Git nem na imagem**: a `SECRET_KEY` e a senha do banco ficam só na tela Environment de cada serviço.

## A API (backend)

```
cd backend
poetry install
poetry run alembic upgrade head
poetry run uvicorn app.main:app --reload
```
Abra http://127.0.0.1:8000/docs

## Como rodar o app (frontend)

Suba a API antes (ela precisa estar na porta 8000). Em outro terminal:
```
cd frontend
flutter pub get
flutter run -d chrome
```
Crie uma conta pela tela de cadastro do app e entre no sistema.

### Estrutura do app (em camadas, como a API)
- `lib/screens/` — telas: login, cadastro, inicial, camisas (a lista), camsia (o detalhe), formulário (criar e editar) e perfil
- `lib/widgets/` — peças reaproveitadas: o guarda de rotas (`rota_protegida.dart`), o menu lateral (`app_drawer.dart`) e o aviso de toda ação (`aviso.dart`)
- `lib/services/` — regras: o login, o cadastro e a sessão (`SessaoService`) e as atividades (`AtividadeService`)
- `lib/repositories/` — o acesso aos dados: `usuario_repository.dart` e `camisa_repository.dart` (os únicos que falam HTTP com a API) e `token_repository.dart` (o único que guarda o token no aparelho)
- `lib/models/` — o formato dos dados (Usuario e Camisa)
- `lib/routes.dart` — o nome de cada tela
- `lib/main.dart` — monta as camadas, restaura a sessão, os Providers e a tabela de rotas

## realizano testes

```bash
cd backend
poetry install --no-root --with dev
poetry run pytest
```


#### Migrações do banco (Alembic)

As tabelas são criadas e alteradas pelas migrações em `backend/alembic/versions`, não pelo código da API. No Render, o `alembic upgrade head` roda sozinho a cada deploy (veja o `Dockerfile`).

Ao mudar um model (nova coluna, nova tabela):

```bash
poetry run alembic revision --autogenerate -m "descreva a mudança"
poetry run alembic upgrade head
```

Outros comandos úteis: `alembic current` (versão atual do banco), `alembic history` (lista de migrações) e `alembic downgrade -1` (desfaz a última).
