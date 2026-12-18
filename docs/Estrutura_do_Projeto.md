# SOGA-BACK

Repositório responsável pela API e pelo banco de dados do **SOGA (Sistema de Organização e Gestão de Arquivos)**.

O `soga-back` reúne o **banco de dados SQLite** e a **API desenvolvida com FastAPI**, responsável por disponibilizar os recursos de acesso e gerenciamento dos dados utilizados pelo sistema. O frontend (React) consome essa API diretamente nos componentes JSX.

## Objetivo

O SOGA tem como objetivo melhorar a organização, o armazenamento e a recuperação de arquivos, proporcionando maior agilidade e eficiência na busca por documentos específicos.

Este repositório é responsável pela API e pela camada de dados do sistema.

## Responsabilidades

- Gerenciamento do banco de dados SQLite;
- Criação e manutenção da estrutura do banco (via modelos do SQLAlchemy);
- Desenvolvimento da API com FastAPI;
- Autenticação de usuários e proteção de rotas com JWT;
- Acesso e gerenciamento dos dados;
- Disponibilização dos recursos necessários para consumo pelo `soga-front`.

## Tecnologias

- Python
- FastAPI
- SQLAlchemy (ORM)
- Pydantic (validação de dados)
- SQLite
- python-jose + passlib (autenticação JWT e hash de senha)

## Estrutura do projeto

```text
soga-back/
├── README.md
├── requirements.txt
├── .gitignore
│
├── docs/
│   ├── Estrutura_do_Projeto.md
│   └── Manual_de_Desenvolvimento.md
│
└── src/
    ├── criar_tabelas.py     (cria as tabelas no banco)
    │
    ├── auth/
    │   ├── security.py      — hash de senha e geração/validação de JWT
    │   └── dependencies.py  — proteção de rotas (exige login)
    │
    └── api/
        ├── main.py
        ├── database.py
        ├── models/
        ├── schemas/          — validação de entrada/saída (Pydantic)
        └── routes/           — endpoints da API (CRUD de cada entidade)
```

### API

A API utiliza o **FastAPI** para disponibilizar os recursos de acesso aos dados do SOGA.

```text
src/api/
├── main.py
├── database.py
├── models/
├── schemas/
└── routes/
```

- `main.py` — inicialização da API e registro das rotas;
- `database.py` — conexão e acesso ao SQLite;
- `models/` — representação das entidades utilizadas pela API (SQLAlchemy);
- `schemas/` — validação dos dados de entrada e saída de cada rota (Pydantic);
- `routes/` — definição das rotas/endpoints da API, com o CRUD de cada entidade.

### Autenticação (`src/auth/`)

- `security.py` — gera o hash da senha no cadastro e cria/valida o token JWT no login;
- `dependencies.py` — usado pelas rotas que exigem login; decodifica o token e identifica o usuário autenticado.

## Arquitetura

O `soga-back` faz parte de uma arquitetura dividida em dois repositórios:

```text
SOGA-FRONT
Interface, estética e aparência
(consome a API diretamente nos componentes React)
        │
        ▼
SOGA-BACK
FastAPI + SQLite
        │
        ▼
Banco de Dados
```

### Repositórios relacionados

- **[soga-front](https://github.com/MuriloAlvesII/soga-frontend.git)** — interface, estética, aparência e experiência de uso do sistema, consome a API deste repositório.
- **[soga-back](https://github.com/MuriloAlvesII/soga-back.git)** — este repositório: API e banco de dados do sistema.

## Status

Em desenvolvimento.

## Projeto

**[SOGA — Sistema de Organização e Gestão de Arquivos](https://github.com/MuriloAlvesII/Sistema-de-Organizacao-e-Gerenciamento-de-Arquivos.git)**
