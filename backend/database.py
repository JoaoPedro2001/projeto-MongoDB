from pymongo import MongoClient, ReadPreference
import socket

# Configuração da URI de conexão com o Replica Set do MongoDB
MONGO_URI = (
    "mongodb://mongo1:27017,mongo2:27017,mongo3:27017/"
    "?replicaSet=rs0"
)

client = MongoClient(MONGO_URI)
db = client["biblioteca"]

# Coleção padrão do banco de dados
books = db["books"]

# Configuração de leitura direcionada exclusivamente ao nó primário
books_primary = db.get_collection(
    "books",
    read_preference=ReadPreference.PRIMARY
)

# Configuração de leitura direcionada preferencialmente aos nós secundários
books_secondary = db.get_collection(
    "books",
    read_preference=ReadPreference.SECONDARY_PREFERRED
)

# Retorna o nome do host do servidor atual
def get_node_name():
    return socket.gethostname()