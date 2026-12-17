# SOGA-BACK

API e banco de dados do **SOGA (Sistema de Organização e Gestão de Arquivos)**, feita com FastAPI + SQLAlchemy, com autenticação via JWT.

Pra entender o que o projeto faz e como ele se organiza, veja [`docs/Estrutura_do_Projeto.md`](docs/Estrutura_do_Projeto.md). Pra entender o fluxo de Git da equipe, veja [`docs/Manual_de_Desenvolvimento.md`](docs/Manual_de_Desenvolvimento.md).

## Como rodar o projeto

### 1. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 2. Criar o banco de dados

Na primeira vez que for rodar o projeto (ou sempre que apagar o arquivo `.db`), crie as tabelas:

```bash
python -m src.criar_tabelas
```

### 3. Subir a API

```bash
uvicorn src.api.main:app --reload
```

A API sobe em `http://127.0.0.1:8000`. A documentação interativa (Swagger) fica em `http://127.0.0.1:8000/docs`.

## Testando a autenticação

Primeiro crie um usuário direto no banco (ainda não existe cadastro público — veja `docs/Estrutura_do_Projeto.md` pra entender por quê) ou use um usuário já existente, e faça login:

```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "seu-email@exemplo.com", "senha": "sua-senha"}'
```

A resposta traz um `access_token`. Use esse token nas rotas protegidas:

```bash
curl -X POST http://localhost:8000/setores/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"nome": "TI", "descricao": "Setor de tecnologia"}'
```

## Status

Em desenvolvimento.
