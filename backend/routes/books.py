from flask import Blueprint, request, jsonify
from database import (
    books,
    books_primary,
    books_secondary,
    get_node_name,
)

books_bp = Blueprint("books", __name__)

# Rota para criação de um novo registro de livro
@books_bp.route("/books", methods=["POST"])
def create_book():
    data = request.json

    result = books_primary.insert_one(data)

    return jsonify({
        "ok": True,
        "id": str(result.inserted_id),
        "written_by": get_node_name(),
        "mode": "PRIMARY_WRITE"
    })

# Rota para leitura de todos os livros utilizando a configuração padrão
@books_bp.route("/books", methods=["GET"])
def get_books():
    data = list(books.find({}, {"_id": 0}))

    return jsonify({
        "ok": True,
        "data": data,
        "read_by": get_node_name(),
        "mode": "DEFAULT"
    })

# Rota para leitura de livros forçando conexão com o nó primário
@books_bp.route("/books/primary", methods=["GET"])
def read_primary():
    data = list(books_primary.find({}, {"_id": 0}))

    return jsonify({
        "ok": True,
        "mode": "PRIMARY",
        "node": get_node_name(),
        "data": data
    })

# Rota para leitura de livros direcionada preferencialmente ao nó secundário
@books_bp.route("/books/secondary", methods=["GET"])
def read_secondary():
    data = list(books_secondary.find({}, {"_id": 0}))

    return jsonify({
        "ok": True,
        "mode": "SECONDARY_PREFERRED",
        "node": get_node_name(),
        "data": data
    })