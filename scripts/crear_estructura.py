import os
import sys
import pymongo
from dotenv import load_dotenv
from datetime import datetime
from pymongo.errors import CollectionInvalid, DuplicateKeyError

# Asegurar soporte UTF-8 en consolas Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")

def crear_estructura_ventas():
    if not MONGO_URI:
        print("❌ Error: MONGO_URI no está configurada en .env")
        return

    client = pymongo.MongoClient(MONGO_URI)
    db = client["ventas_db"]

    print("🏗️ Creando estructura de base de datos de ventas...\n")

    # 1. Crear colecciones OLTP (Transaccionales)
    print("📦 Creando colecciones transaccionales (OLTP)...")
    colecciones_oltp = ["clientes", "productos", "ventas"]
    colecciones_existentes = db.list_collection_names()

    for col in colecciones_oltp:
        if col not in colecciones_existentes:
            try:
                db.create_collection(col)
                print(f"  ✅ Colección '{col}' creada")
            except CollectionInvalid:
                print(f"  ℹ️ Colección '{col}' ya existe")
        else:
            print(f"  ℹ️ Colección '{col}' ya existente (verificada)")

    # 2. Crear índices para optimizar consultas
    print("\n🔍 Creando índices...")
    db.clientes.create_index([("email", 1)], unique=True)
    db.productos.create_index([("sku", 1)], unique=True)
    db.ventas.create_index([("fecha_venta", -1)])
    db.ventas.create_index([("cliente_id", 1)])
    print("  ✅ Índices creados exitosamente")

    # 3. Insertar datos de prueba
    print("\n📝 Insertando datos de prueba...")

    cliente_ejemplo = {
        "codigo_cliente": "CLI001",
        "nombre": "Juan Pérez",
        "email": "juan.perez@email.com",
        "telefono": "3001234567",
        "direccion": {
            "calle": "Calle 123 #45-67",
            "ciudad": "Bogotá",
            "pais": "Colombia"
        },
        "fecha_registro": datetime.now(),
        "activo": True
    }
    
    try:
        cliente_existente = db.clientes.find_one({"codigo_cliente": "CLI001"})
        if not cliente_existente:
            db.clientes.insert_one(cliente_ejemplo)
            print("  ✅ Cliente de prueba insertado")
        else:
            print("  ℹ️ Cliente de prueba ya existe en la colección")
    except DuplicateKeyError:
        print("  ℹ️ Cliente de prueba ya registrado")

    producto_ejemplo = {
        "sku": "PROD001",
        "nombre": "Laptop Dell XPS 15",
        "categoria": "Electrónica",
        "precio_unitario": 4500000,
        "stock": 25,
        "proveedor": "Dell Colombia S.A.S",
        "fecha_creacion": datetime.now()
    }
    
    try:
        producto_existente = db.productos.find_one({"sku": "PROD001"})
        if not producto_existente:
            db.productos.insert_one(producto_ejemplo)
            print("  ✅ Producto de prueba insertado")
        else:
            print("  ℹ️ Producto de prueba ya existe en la colección")
    except DuplicateKeyError:
        print("  ℹ️ Producto de prueba ya registrado")

    # Obtener referencias de cliente y producto para la venta
    cli_doc = db.clientes.find_one({"codigo_cliente": "CLI001"})
    prod_doc = db.productos.find_one({"sku": "PROD001"})

    if cli_doc and prod_doc:
        venta_existente = db.ventas.find_one({"numero_factura": "FAC-2026-0001"})
        if not venta_existente:
            venta_ejemplo = {
                "numero_factura": "FAC-2026-0001",
                "cliente_id": cli_doc["_id"],
                "fecha_venta": datetime.now(),
                "items": [
                    {
                        "producto_id": prod_doc["_id"],
                        "cantidad": 1,
                        "precio_unitario": 4500000,
                        "subtotal": 4500000
                    }
                ],
                "total": 4500000,
                "metodo_pago": "Tarjeta de Crédito",
                "estado": "Completada"
            }
            db.ventas.insert_one(venta_ejemplo)
            print("  ✅ Venta de prueba insertada")
        else:
            print("  ℹ️ Venta de prueba ya existe en la colección")

    # 4. Crear colección OLAP (Analítica)
    print("\n📊 Creando colección analítica (OLAP)...")
    if "ventas_analiticas" not in db.list_collection_names():
        try:
            db.create_collection("ventas_analiticas")
            print("  ✅ Colección 'ventas_analiticas' creada")
        except CollectionInvalid:
            print("  ℹ️ Colección 'ventas_analiticas' ya existe")
    else:
        print("  ℹ️ Colección 'ventas_analiticas' ya existente (verificada)")

    print("\n✅ ¡Estructura de ventas creada exitosamente en Atlas!")
    print("🔍 Abre MongoDB Compass para ver las colecciones creadas.")

    client.close()

if __name__ == "__main__":
    crear_estructura_ventas()
