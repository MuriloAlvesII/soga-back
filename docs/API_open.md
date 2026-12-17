## API em Produção

A API **SOGA-BACK** está publicada e hospedada na plataforma [Render](https://render.com/).

### Acessos

- **URL da API:** https://soga-back.onrender.com
- **Documentação Swagger:** https://soga-back.onrender.com/docs

### Tecnologias utilizadas

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Uvicorn
- Render (Hospedagem)

### Banco de Dados

O projeto utiliza PostgreSQL para armazenamento e gerenciamento dos dados.

A conexão com o banco é realizada por meio da variável de ambiente `DATABASE_URL`, configurada diretamente no painel do Render.

### Hospedagem e Deploy

A aplicação está hospedada no Render, com integração ao repositório GitHub.

O processo de implantação utiliza:

- Instalação das dependências através do `requirements.txt`.
- Criação das tabelas do banco de dados.
- Inicialização da aplicação com Uvicorn.

### Status da Implantação

**API publicada e operacional.**

---