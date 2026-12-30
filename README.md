# 🛒 CRUD de Produtos

Aplicação completa para **cadastrar, listar, buscar, atualizar e apagar produtos**: uma interface web feita em Streamlit, uma API em FastAPI e um banco de dados PostgreSQL. Tudo roda em containers Docker e sobe com **um único comando**.

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.169-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.69-FF4B4B?logo=streamlit&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-4169E1?logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.1-D71F00?logo=sqlalchemy&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-2.14-E92063?logo=pydantic&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)

> Meu primeiro projeto completo, de ponta a ponta, desenvolvido durante a trilha de Python da **Jornada de Dados**.

---

## 📋 Sumário

- [Funcionalidades](#-funcionalidades)
- [Arquitetura](#️-arquitetura)
- [Tecnologias](#️-tecnologias)
- [Como rodar no seu computador](#-como-rodar-no-seu-computador)
- [Rotas da API](#-rotas-da-api)
- [Estrutura de pastas](#-estrutura-de-pastas)
- [Comandos úteis](#-comandos-úteis)
- [O que aprendi](#-o-que-aprendi)

---

## ✨ Funcionalidades

- ➕ **Cadastrar** produtos com nome, descrição, preço, categoria e e-mail do fornecedor
- 📄 **Listar** todos os produtos numa tabela
- 🔍 **Buscar** um produto pelo ID
- ✏️ **Atualizar** só os campos desejados, sem apagar os outros
- 🗑️ **Apagar** produtos
- ✅ **Validar os dados**: preço precisa ser positivo e o e-mail precisa ser válido, com mensagens de erro claras na tela
- 📚 **Documentação interativa** da API, gerada automaticamente pelo FastAPI

---

## 🏗️ Arquitetura

O projeto é dividido em três serviços, cada um no seu próprio container:

```mermaid
flowchart LR
    U([👤 Usuário]) -->|navegador| F
    subgraph Docker Compose
        F[🎨 Frontend<br/>Streamlit<br/>:8501] -->|HTTP / JSON| B[⚙️ Backend<br/>FastAPI<br/>:8000]
        B -->|SQLAlchemy| D[(🐘 PostgreSQL<br/>:5432)]
    end
```

O caminho de uma requisição:

1. O usuário preenche o formulário no **Streamlit**.
2. O Streamlit envia os dados em JSON para a **API**.
3. O **Pydantic** valida os dados (tipos, preço positivo, e-mail válido).
4. O **SQLAlchemy** transforma os dados em SQL e grava no **PostgreSQL**.
5. A resposta volta em JSON e o Streamlit mostra o resultado na tela.

---

## 🛠️ Tecnologias

| Camada | Tecnologia | Para que serve |
|---|---|---|
| **Frontend** | [Streamlit](https://streamlit.io/) | interface web feita só com Python |
| | [Requests](https://requests.readthedocs.io/) | envia as requisições do frontend para a API |
| | [Pandas](https://pandas.pydata.org/) | organiza os produtos em tabela |
| **Backend** | [FastAPI](https://fastapi.tiangolo.com/) | framework da API REST |
| | [Uvicorn](https://www.uvicorn.org/) | servidor que roda a API |
| | [Pydantic](https://docs.pydantic.dev/) | validação dos dados de entrada e saída |
| | [SQLAlchemy](https://www.sqlalchemy.org/) | ORM: conversa com o banco usando classes Python |
| | [Psycopg 3](https://www.psycopg.org/psycopg3/) | driver de conexão com o PostgreSQL |
| **Banco de dados** | [PostgreSQL 17](https://www.postgresql.org/) | armazenamento dos produtos |
| **Infraestrutura** | [Docker](https://www.docker.com/) + Docker Compose | containers e orquestração dos serviços |
| **Ferramentas** | [Poetry](https://python-poetry.org/) | gerenciamento de dependências |
| | [Ruff](https://docs.astral.sh/ruff/) | linter e formatador de código |

---

## 🚀 Como rodar no seu computador

### Pré-requisitos

Você só precisa de duas coisas instaladas:

- [Git](https://git-scm.com/downloads)
- [Docker](https://docs.docker.com/get-docker/) (com o Docker Compose, que já vem junto nas versões atuais)

> 💡 **Não precisa instalar Python, PostgreSQL nem nenhuma biblioteca.** O Docker cuida de tudo.

### Passo a passo

**1. Clone o repositório**

```bash
git clone https://github.com/Pradolp/crud-teste.git
cd crud-teste
```

**2. Suba os containers**

```bash
docker compose up -d --build
```

Na primeira vez, o Docker baixa as imagens e instala as dependências, o que pode levar alguns minutos.

**3. Confira se está tudo rodando**

```bash
docker compose ps
```

Os três serviços (`postgres`, `backend` e `frontend`) devem aparecer como **Up**.

**4. Acesse no navegador**

| O que | Endereço |
|---|---|
| 🎨 Aplicação (Streamlit) | http://localhost:8501 |
| 📚 Documentação da API (Swagger) | http://localhost:8000/docs |
| ⚙️ API | http://localhost:8000/products |

**5. Para desligar**

```bash
docker compose stop
```

Os dados ficam salvos, e na próxima vez basta rodar `docker compose up -d`.

---

## 📡 Rotas da API

| Método | Rota | Descrição | Respostas |
|---|---|---|---|
| `GET` | `/products` | lista todos os produtos | `200` |
| `GET` | `/products/{product_id}` | busca um produto pelo ID | `200`, `404` |
| `POST` | `/products` | cadastra um produto | `200`, `422` |
| `PUT` | `/products/{product_id}` | atualiza os campos enviados | `200`, `404`, `422` |
| `DELETE` | `/products/{product_id}` | apaga um produto | `200`, `404` |

### Exemplo: cadastrar um produto

```bash
curl -X POST http://localhost:8000/products \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Cadeira de escritório",
    "description": "Ergonômica, com apoio de braço",
    "price": 899.90,
    "categoria": "Móveis",
    "email_fornecedor": "vendas@fornecedor.com"
  }'
```

Resposta:

```json
{
  "name": "Cadeira de escritório",
  "description": "Ergonômica, com apoio de braço",
  "price": 899.9,
  "categoria": "Móveis",
  "email_fornecedor": "vendas@fornecedor.com",
  "id": 1,
  "created_at": "2026-12-28T14:38:51.295003Z"
}
```

O `id` e o `created_at` são gerados automaticamente pelo banco.

---

## 📁 Estrutura de pastas

```
.
├── backend/
│   ├── main.py            # ponto de entrada: cria o app e as tabelas
│   ├── router.py          # rotas da API (GET, POST, PUT, DELETE)
│   ├── crud.py            # funções que leem e gravam no banco
│   ├── models.py          # tabela "products" (SQLAlchemy)
│   ├── schemas.py         # formatos e validação dos dados (Pydantic)
│   ├── database.py        # conexão com o PostgreSQL
│   ├── requirements.txt   # dependências do container
│   └── Dockerfile
├── frontend/
│   ├── app.py             # interface em Streamlit
│   ├── .streamlit/
│   │   └── config.toml    # cores do tema
│   ├── logo.png
│   ├── requirements.txt
│   └── Dockerfile
├── docker-compose.yml     # orquestra os 3 serviços
├── pyproject.toml         # dependências do projeto (Poetry)
└── poetry.lock            # versões exatas das dependências
```

---

## 🧰 Comandos úteis

| Comando | O que faz |
|---|---|
| `docker compose up -d` | liga todos os serviços em segundo plano |
| `docker compose up -d --build` | liga montando as imagens de novo (use após mudar um Dockerfile ou um requirements.txt) |
| `docker compose ps` | mostra os serviços e as portas |
| `docker compose logs -f backend` | acompanha os logs da API ao vivo |
| `docker compose restart backend` | reinicia a API (use após alterar um arquivo `.py`) |
| `docker compose stop` | desliga tudo, mantendo os dados |
| `docker compose down -v` | ⚠️ desliga e **apaga todos os dados** do banco |

### Ver os dados direto no banco

```bash
docker compose exec postgres psql -U user -d mydatabase -c "SELECT * FROM products;"
```

### Desenvolvimento local (opcional)

Para editar o código com autocompletar no editor, instale as dependências com o [Poetry](https://python-poetry.org/):

```bash
poetry install --with frontend
```

Se adicionar uma biblioteca nova, gere de novo o `requirements.txt` correspondente:

```bash
# backend
poetry export -f requirements.txt --without-hashes --output backend/requirements.txt

# frontend
poetry export -f requirements.txt --only frontend --without-hashes --output frontend/requirements.txt
```

> O comando `export` precisa do plugin: `poetry self add poetry-plugin-export`.

---

## 📚 O que aprendi

Este foi o meu primeiro projeto completo, e com ele aprendi a:

- 🧱 Separar uma aplicação em **camadas**: interface, API e banco de dados
- 🗄️ Modelar tabelas com o **ORM do SQLAlchemy** sem escrever SQL na mão
- ✅ Validar dados com **schemas do Pydantic** e entender a diferença entre *model* e *schema*
- 🔌 Criar uma **API REST** com FastAPI, usando injeção de dependência (`Depends`) e códigos HTTP (200, 404, 422)
- 🐳 Containerizar serviços com **Dockerfile** e orquestrá-los com **Docker Compose** (redes, volumes, portas)
- 📦 Gerenciar dependências com **Poetry** e manter o código padronizado com **Ruff**
- 🧪 Testar uma API com `curl`, Swagger (`/docs`) e Postman

---

## ⚠️ Observação

As credenciais do banco (`user` / `password`) estão escritas diretamente no `docker-compose.yml` por ser um **projeto de estudo**, rodando só na máquina local. Num ambiente de produção, elas ficariam num arquivo `.env` fora do repositório.

---

<p align="center">
  Feito com 💙 por <a href="https://github.com/Pradolp">Lucas</a> durante a <b>Jornada de Dados</b>
</p>
