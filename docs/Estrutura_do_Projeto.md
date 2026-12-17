# SOGA-BACK

Repositório responsável pelo gerenciamento dos dados do **SOGA (Sistema de Organização e Gestão de Arquivos)**.

O `soga-back` reúne o **banco de dados SQLite** e a **API desenvolvida com FastAPI**, responsável por disponibilizar os recursos de acesso e gerenciamento dos dados utilizados pelo sistema.

## Objetivo

O SOGA tem como objetivo melhorar a organização, o armazenamento e a recuperação de arquivos, proporcionando maior agilidade e eficiência na busca por documentos específicos.

Este repositório é responsável pela camada de dados do sistema.

## Responsabilidades

- Gerenciamento do banco de dados SQLite;
- Criação e manutenção da estrutura do banco;
- Controle das migrations;
- Inserção de dados iniciais para desenvolvimento e testes;
- Desenvolvimento da API com FastAPI;
- Acesso e gerenciamento dos dados;
- Disponibilização dos recursos necessários para integração com o `soga-back`.

## Tecnologias

- Python
- FastAPI
- SQLite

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
    ├── criar_tabelas.py          
    │
    ├── auth/
    │   ├── security.py     — hash de senha e geração/validação de JWT
    │   └── dependencies.py — proteção de rotas (exige login)
    │
    └── api/
        ├── main.py
        ├── database.py
        ├── models/
        ├── schemas/         — validação de entrada/saída (Pydantic)
        └── routes/          — endpoints da API (CRUD de cada entidade)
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

- `models/` — representação das entidades utilizadas pela API (SQLAlchemy);
- `schemas/` — validação dos dados de entrada e saída de cada rota (Pydantic);
- `routes/` — definição das rotas/endpoints da API;
- `auth/` (em `src/auth/`) — autenticação com JWT e proteção de rotas.

## Arquitetura

O `soga-back` faz parte de uma arquitetura dividida em três repositórios:

```text
SOGA-FRONT
Interface, estética e aparência
        │
        ▼
SOGA-BACK
Integração entre Front e DB
        │
        ▼
SOGA-DB
FastAPI + SQLite
        │
        ▼
Banco de Dados
```

### Repositórios relacionados

- **[soga-front](https://github.com/MuriloAlvesII/soga-frontend.git)** — interface, estética, aparência e experiência de uso do sistema.
- **[soga-back](https://github.com/MuriloAlvesII/soga-db.git)** — API e banco de dados do sistema.

## Status

Em desenvolvimento.

## Projeto

**[SOGA — Sistema de Organização e Gestão de Arquivos](https://github.com/MuriloAlvesII/Sistema-de-Organizacao-e-Gerenciamento-de-Arquivos.git)**
