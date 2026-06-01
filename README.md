# 🏦 Desafio: API Bancária com FastAPI

Este projeto consiste no desenvolvimento de uma API assíncrona para um sistema bancário simples, utilizando o framework **FastAPI**. O objetivo principal é simular operações bancárias essenciais de forma rápida, moderna e totalmente documentada.

---

## 🚀 Funcionalidades

* **Cadastro de Clientes:** Criação de novos usuários com validação de dados.
* **Abertura de Contas:** Vinculação de contas correntes a clientes cadastrados.
* **Operações Financeiras:** Realização de depósitos, saques e transferências entre contas.
* **Extrato Bancário:** Consulta de histórico detalhado de movimentações.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.10+**
* **FastAPI** — Framework web moderno e de alto desempenho.
* **Uvicorn** — Servidor ASGI para rodar a aplicação.
* **Pydantic** — Validação de dados e gerenciamento de configurações.

---

## 🔧 Como Executar o Projeto Localmente

### 1. Clonar o Repositório
```bash
git clone https://github.com
cd desafio-api-bancaria-fastapi-
```

### 2. Criar e Ativar o Ambiente Virtual
```bash
# No Windows:
python -m venv venv
.\venv\Scripts\activate

# No Linux/macOS:
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar as Dependências
```bash
pip install fastapi uvicorn pydantic
```

### 4. Rodar o Servidor
```bash
uvicorn main:app --reload
```
O servidor iniciará no endereço local: `http://127.0.0.1:8000`

---

## 📖 Documentação da API

Uma das grandes vantagens do FastAPI é a documentação gerada automaticamente. Com o servidor rodando, você pode acessar:

* **Swagger UI (Interativo):** `http://127.0.0`
* **Redoc:** `http://127.0.0`

---

## 👤 Autor

* **Joyce Pimentel** — [@joypimentelll-cpu](https://github.com)
