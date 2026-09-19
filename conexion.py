import os
import sys
import pymongo
from dotenv import load_dotenv
from pymongo.errors import ConnectionFailure, ConfigurationError, OperationFailure

# Asegurar soporte UTF-8 en consolas Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")

def conectar_mongodb():
    """
    Establece y valida la conexión con el cluster de MongoDB Atlas.
    Retorna la tupla (client, db) o (None, None) en caso de error.
    """
    try:
        print("🔄 Intentando conectar a MongoDB Atlas...")
        if not MONGO_URI:
            raise ConfigurationError("La variable de entorno MONGO_URI no está definida en el archivo .env")

        client = pymongo.MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        client.admin.command('ping')
        print("✅ ¡Conexión exitosa a MongoDB Atlas!")
        db = client["ventas_db"]
        return client, db
    except ConnectionFailure:
        print("❌ Error: No se pudo contactar al servidor de MongoDB Atlas.")
    except ConfigurationError as e:
        print(f"❌ Error de configuración: {e}")
    except OperationFailure as e:
        print(f"❌ Error de autenticación/operación: {e}")
    return None, None

if __name__ == "__main__":
    client, db = conectar_mongodb()
    if client:
        client.close()
        print("🔒 Conexión cerrada.")