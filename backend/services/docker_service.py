import docker
from database import client

docker_client = docker.from_env()

# Retorna o nome do host do nó que atua como primário no momento
def get_primary():
    status = client.admin.command("replSetGetStatus")

    for member in status["members"]:
        if member["stateStr"] == "PRIMARY":
            return member["name"].split(":")[0]

    return None

# Interrompe o container Docker correspondente ao nó primário atual
def stop_primary():
    primary = get_primary()

    if primary is None:
        return None

    container = docker_client.containers.get(primary)
    container.stop()

    return primary

# Inicia o container Docker correspondente ao nome do nó informado
def start_node(node_name):
    container = docker_client.containers.get(node_name)
    container.start()