# API Flask JWT

API REST desenvolvida com Flask utilizando autenticação JWT e operações CRUD completas para gerenciamento de tarefas.

---

# 🚀 Tecnologias utilizadas

* Python
* Flask
* Flask-JWT-Extended
* Flask-SQLAlchemy
* Flask-Migrate
* SQLite
* Swagger (Flasgger)

---

# 📌 Funcionalidades

✅ Login com JWT
✅ Rotas protegidas
✅ CRUD completo de tarefas
✅ Banco de dados SQLite
✅ Documentação Swagger
✅ Estrutura organizada com Blueprints

---

# 🔐 Autenticação

A API utiliza autenticação JWT.

Para acessar as rotas protegidas é necessário:

1. Fazer login
2. Copiar o token JWT
3. Enviar no Header:

```txt
Authorization: Bearer SEU_TOKEN
```

---

# 📂 Estrutura do projeto

```txt
api-flask-jwt/
│
├── app/
│   ├── __init__.py
│   ├── auth.py
│   ├── models.py
│   └── routes.py
│
├── config.py
├── requirements.txt
├── run.py
├── .env
└── README.md
```

---

# ⚙️ Como executar o projeto

## 1. Clone o repositório

```bash
git clone https://github.com/Ailton-Junior593/api-Flask
```

---

## 2. Acesse a pasta

```bash
cd api-flask-jwt
```

---

## 3. Crie o ambiente virtual

### Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 4. Instale as dependências

```bash
pip install -r requirements.txt
```

---

## 5. Execute o projeto

```bash
python run.py
```

---

# 🌐 Rotas da API

| Método | Endpoint    | Descrição        |
| ------ | ----------- | ---------------- |
| POST   | /login      | Login JWT        |
| POST   | /tasks      | Criar tarefa     |
| GET    | /tasks      | Listar tarefas   |
| GET    | /tasks/<id> | Buscar tarefa    |
| PUT    | /tasks/<id> | Atualizar tarefa |
| DELETE | /tasks/<id> | Deletar tarefa   |

---

# 📄 Swagger

A documentação da API pode ser acessada em:

```txt
http://127.0.0.1:5000/apidocs
```

---

# 🧠 Aprendizados

Durante o desenvolvimento deste projeto foram praticados conceitos como:

* APIs REST
* CRUD
* JWT Authentication
* Headers HTTP
* SQLAlchemy
* Blueprints
* Organização backend
* Git e GitHub

---

# 👨‍💻 Autor

Ailton Junior
