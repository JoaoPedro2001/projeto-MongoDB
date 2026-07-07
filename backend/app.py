from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
from database import client
from routes.books import books_bp
from services.docker_service import stop_primary, start_node

app = Flask(__name__)
CORS(app)

stopped_node = None

# Registro de rotas do blueprint
app.register_blueprint(books_bp)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ping")
def ping():
    client.admin.command("ping")
    return {"status": "MongoDB conectado!"}

# Retorna o status atual dos membros do replica set
@app.route("/replica-status")
def replica_status():
    try:
        status = client.admin.command("replSetGetStatus")

        members = [
            {
                "name": m["name"],
                "state": m["stateStr"],
                "health": m["health"]
            }
            for m in status.get("members", [])
        ]

        return jsonify({
            "ok": True,
            "set": status.get("set"),
            "members": members
        })

    except Exception as e:
        return jsonify({
            "ok": False,
            "error": str(e)
        }), 500
    
# Gerencia a simulação de failover interrompendo ou iniciando nós
@app.route("/failover", methods=["POST"])
def failover():
    global stopped_node

    if stopped_node is None:
        stopped_node = stop_primary()

        return jsonify({
            "ok": True,
            "action": "STOPPED",
            "node": stopped_node
        })
    else:
        start_node(stopped_node)

        node = stopped_node
        stopped_node = None

        return jsonify({
            "ok": True,
            "action": "STARTED",
            "node": node
        })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)