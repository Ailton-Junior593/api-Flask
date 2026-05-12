from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

from app import db
from app.models import Task

main = Blueprint("main", __name__)


# HOME
@main.route("/", methods=["GET"])
def home():
    """
    Página inicial da API
    ---
    tags:
      - Home
    responses:
      200:
        description: API funcionando
    """

    return jsonify({
        "message": "API Flask JWT funcionando"
    })


# CREATE TASK
@main.route("/tasks", methods=["POST"])
@jwt_required()
def create_task():
    """
    Criar uma tarefa
    ---
    tags:
      - Tasks
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            title:
              type: string
            description:
              type: string

    responses:
      201:
        description: Tarefa criada com sucesso
    """

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "JSON inválido"
        }), 400

    if "title" not in data:
        return jsonify({
            "error": "O campo title é obrigatório"
        }), 400

    task = Task(
        title=data["title"],
        description=data.get("description")
    )

    db.session.add(task)
    db.session.commit()

    return jsonify(task.to_dict()), 201


# READ ALL TASKS
@main.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():
    """
    Listar todas as tarefas
    ---
    tags:
      - Tasks
    responses:
      200:
        description: Lista de tarefas
    """

    tasks = Task.query.all()

    return jsonify([
        task.to_dict() for task in tasks
    ])


# READ ONE TASK
@main.route("/tasks/<int:id>", methods=["GET"])
@jwt_required()
def get_task(id):
    """
    Buscar tarefa por ID
    ---
    tags:
      - Tasks
    parameters:
      - name: id
        in: path
        type: integer
        required: true

    responses:
      200:
        description: Tarefa encontrada
      404:
        description: Tarefa não encontrada
    """

    task = Task.query.get_or_404(id)

    return jsonify(task.to_dict())


# UPDATE TASK
@main.route("/tasks/<int:id>", methods=["PUT"])
@jwt_required()
def update_task(id):
    """
    Atualizar tarefa
    ---
    tags:
      - Tasks
    parameters:
      - name: id
        in: path
        type: integer
        required: true

    responses:
      200:
        description: Tarefa atualizada
    """

    task = Task.query.get_or_404(id)

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "JSON inválido"
        }), 400

    task.title = data.get("title", task.title)
    task.description = data.get("description", task.description)

    db.session.commit()

    return jsonify(task.to_dict())


# DELETE TASK
@main.route("/tasks/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_task(id):
    """
    Deletar tarefa
    ---
    tags:
      - Tasks
    parameters:
      - name: id
        in: path
        type: integer
        required: true

    responses:
      200:
        description: Tarefa deletada
    """

    task = Task.query.get_or_404(id)

    db.session.delete(task)
    db.session.commit()

    return jsonify({
        "message": "Tarefa deletada com sucesso"
    })