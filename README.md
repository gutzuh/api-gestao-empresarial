# API de Gestão Empresarial

API REST para cadastros e operações essenciais de uma pequena empresa. Este repositório contém um scaffold executável com FastAPI, PostgreSQL, SQLAlchemy e Docker Compose.

## Funcionalidades previstas

- Autenticação JWT e autorização baseada em papéis.
- Clientes, funcionários, fornecedores e produtos.
- Movimentações rastreáveis de estoque.
- Relatórios e logs de auditoria.
- Documentação OpenAPI/Swagger.

## Tecnologias

Python 3.12+, FastAPI, PostgreSQL, SQLAlchemy 2, psycopg e Docker Compose.

## Executar com Docker

```bash
docker compose up --build
```

A API ficará disponível em `http://localhost:8000`. A documentação interativa fica em `http://localhost:8000/docs`.

Endpoints iniciais:

- `GET /health` — verifica se a API está em execução.
- `GET /health/ready` — verifica também a conexão com PostgreSQL.

## Executar localmente

1. Copie `.env.example` para `.env` e ajuste `DATABASE_URL` se necessário.
2. Crie e ative um ambiente virtual Python.
3. Instale as dependências com `pip install -r requirements.txt`.
4. Inicie a API com `uvicorn app.main:app --reload`.

O banco deve estar ativo antes de consultar `/health/ready`.

## Estrutura

```text
app/
	database.py   # engine e conexão com PostgreSQL
	main.py       # aplicação FastAPI e endpoints de saúde
compose.yaml
Dockerfile
```

## Próximos passos

1. Adicionar Alembic e migrations.
2. Modelar usuários, empresas, produtos e movimentações.
3. Implementar autenticação, autorização e auditoria.
4. Adicionar testes automatizados para as regras de negócio.

## Segurança

As credenciais do Compose são apenas para desenvolvimento local. Não reutilize essas credenciais em produção. Não versione arquivos `.env` ou segredos.

## Publicar como repositório independente

Esta pasta é a raiz do repositório. Crie um repositório vazio no GitHub e conecte-o como remoto antes do primeiro push.
