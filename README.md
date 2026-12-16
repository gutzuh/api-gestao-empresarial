# API de Gestão Empresarial

API REST para cadastros e operações essenciais de uma pequena empresa. Este repositório contém um scaffold executável com FastAPI, PostgreSQL, SQLAlchemy e Docker Compose.

## Funcionalidades previstas

- Autenticação JWT e autorização baseada em papéis.
- Clientes, funcionários, fornecedores e produtos.
- Movimentações rastreáveis de estoque.
- Relatórios e logs de auditoria.
- Documentação OpenAPI/Swagger.

## Stack

**Implementado no scaffold:** Python 3.12+, FastAPI, PostgreSQL, SQLAlchemy 2, psycopg e Docker Compose.

**Stack planejada para evoluir o produto:** Alembic para migrations, Pydantic para contratos, PyJWT para JWT e Redis apenas se cache ou limitação distribuída de requisições forem necessários. A escolha de FastAPI mantém uma API tipada e documentação OpenAPI automática; Redis não é requisito do MVP.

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

Para executar os testes de health/readiness: `pytest -q`. Eles simulam a disponibilidade do banco e não exigem PostgreSQL; o endpoint de readiness também deve ser validado manualmente com banco ativo no Docker Compose.

O banco deve estar ativo antes de consultar `/health/ready`.

## Estrutura

```text
app/
	database.py   # engine e conexão com PostgreSQL
	main.py       # aplicação FastAPI e endpoints de saúde
compose.yaml
Dockerfile
```

## Próximos passos detalhados

### Curto prazo
1. Criar migrations Alembic e congelar um schema inicial versionado.
2. Implementar empresas/tenant e usuários com papéis administradores, operadores e leitores.
3. Adicionar autenticação JWT com renovação curta, logout seguro e validação por middleware.
4. Criar CRUD de clientes, fornecedores e produtos com filtros, paginação e soft delete.
5. Cobrir os endpoints com pytest e PostgreSQL isolado para testes de integração.

### Médio prazo
1. Modelar pedidos de compra/venda e movimentações de estoque com transações.
2. Implementar logs de auditoria sem registrar dados sensíveis desnecessariamente.
3. Adicionar relatórios por período de faturamento, compras, estoque e inadimplência.
4. Configurar observabilidade com métricas HTTP, traces distribuídos e logs estruturados.
5. Avaliar Redis apenas para cache compartilhado ou rate limiting distribuído.

### Critérios antes de considerar produção
- Separação segura de dados por empresa.
- Migrações reversíveis, backups e política de retenção.
- Testes de autorização, concorrência e falhas de banco.
- Segredos gerenciados fora do repositório e HTTPS obrigatório.

## Segurança

As credenciais do Compose são apenas para desenvolvimento local. Não reutilize essas credenciais em produção. Não versione arquivos `.env` ou segredos.

## Publicar como repositório independente

Esta pasta é a raiz do repositório. Crie um repositório vazio no GitHub e conecte-o como remoto antes do primeiro push.
