import os
import sys
import random
import pymongo
from dotenv import load_dotenv
from faker import Faker
import time

# Asegurar soporte UTF-8 en consolas Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")
fake = Faker('es_CO')

# Cantidades a generar según requerimientos
NUM_CLIENTES = 5000
NUM_PRODUCTOS = 1000
NUM_VENTAS = 50000
BATCH_SIZE = 1000

def conectar_bd():
    if not MONGO_URI:
        raise ValueError("MONGO_URI no está configurada en el archivo .env")
    client = pymongo.MongoClient(MONGO_URI)
    return client["ventas_db"]

def insertar_en_lotes(coleccion, datos, nombre_entidad):
    """Inserta datos en bloques (Batch Insert), ignorando duplicados si existen."""
    total = len(datos)
    print(f"📦 Insertando {total} {nombre_entidad} en lotes de {BATCH_SIZE}...")

    for i in range(0, total, BATCH_SIZE):
        lote = datos[i:i + BATCH_SIZE]
        try:
            resultado = coleccion.insert_many(lote, ordered=False)
            progreso = min(i + BATCH_SIZE, total)
            print(f"  ➡️ Progreso: {progreso}/{total} ({(progreso/total)*100:.1f}%)")
        except pymongo.errors.BulkWriteError as e:
            insertados = e.details.get('nInserted', 0)
            progreso = min(i + BATCH_SIZE, total)
            omitidos = len(lote) - insertados
            print(f"  ⚠️ Progreso: {progreso}/{total} (Se omitieron {omitidos} duplicados)")

    print(f"  ✅ Proceso de {nombre_entidad} finalizado.\n")

def generar_datos():
    print("🚀 Iniciando generación de datos masivos para MongoDB Atlas...\n")
    try:
        db = conectar_bd()
    except Exception as e:
        print(f"❌ Error al conectar a la base de datos: {e}")
        return

    inicio_total = time.time()

    # 1. GENERAR CLIENTES
    print("👤 Generando clientes...")
    clientes = []
    for _ in range(NUM_CLIENTES):
        clientes.append({
            "codigo_cliente": f"CLI{random.randint(10000, 99999)}",
            "nombre": fake.name(),
            "email": f"{fake.user_name()}{random.randint(1000, 9999)}@{fake.free_email_domain()}",
            "telefono": fake.phone_number(),
            "direccion": {
                "calle": fake.street_address(),
                "ciudad": fake.city(),
                "pais": "Colombia"
            },
            "fecha_registro": fake.date_time_between(start_date='-2y', end_date='now'),
            "activo": random.choice([True, True, True, False])
        })
    insertar_en_lotes(db.clientes, clientes, "clientes")

    clientes_ids = [c["_id"] for c in db.clientes.find({}, {"_id": 1})]
    if not clientes_ids:
        print("❌ Error: No se encontraron clientes en la base de datos para asociar ventas.")
        return

    # 2. GENERAR PRODUCTOS
    print("📦 Generando productos...")
    categorias = ["Electrónica", "Hogar", "Ropa", "Deportes", "Juguetes", "Libros"]
    productos = []
    for _ in range(NUM_PRODUCTOS):
        productos.append({
            "sku": f"PROD{random.randint(10000, 99999)}",
            "nombre": f"{fake.word().capitalize()} {fake.word().capitalize()}",
            "categoria": random.choice(categorias),
            "precio_unitario": round(random.uniform(10000, 5000000), 2),
            "stock": random.randint(0, 500),
            "proveedor": fake.company(),
            "fecha_creacion": fake.date_time_between(start_date='-1y', end_date='now')
        })
    insertar_en_lotes(db.productos, productos, "productos")

    productos_db = list(db.productos.find({}, {"_id": 1, "precio_unitario": 1, "nombre": 1}))
    if not productos_db:
        print("❌ Error: No se encontraron productos en la base de datos para asociar ventas.")
        return

    # 3. GENERAR VENTAS
    print(f"💰 Generando {NUM_VENTAS} ventas (inserción continua por lotes)...")
    metodos_pago = ["Tarjeta de Crédito", "Tarjeta Débito", "Nequi", "DaviPlata", "Efectivo", "PSE"]
    estados = ["Completada", "Completada", "Completada", "Pendiente", "Cancelada"]

    ventas_buffer = []
    ventas_insertadas_total = 0

    for idx in range(1, NUM_VENTAS + 1):
        num_items = random.randint(1, 5)
        items_muestra = random.sample(productos_db, min(num_items, len(productos_db)))

        total_venta = 0
        items_detalle = []

        for prod in items_muestra:
            cantidad = random.randint(1, 3)
            subtotal = prod["precio_unitario"] * cantidad
            total_venta += subtotal

            items_detalle.append({
                "producto_id": prod["_id"],
                "nombre_producto": prod["nombre"],
                "cantidad": cantidad,
                "precio_unitario": prod["precio_unitario"],
                "subtotal": round(subtotal, 2)
            })

        ventas_buffer.append({
            "numero_factura": f"FAC-{fake.year()}-{random.randint(100000, 999999)}",
            "cliente_id": random.choice(clientes_ids),
            "fecha_venta": fake.date_time_between(start_date='-1y', end_date='now'),
            "items": items_detalle,
            "total": round(total_venta, 2),
            "metodo_pago": random.choice(metodos_pago),
            "estado": random.choice(estados)
        })

        if len(ventas_buffer) >= BATCH_SIZE:
            db.ventas.insert_many(ventas_buffer, ordered=False)
            ventas_insertadas_total += len(ventas_buffer)
            ventas_buffer = []
            porcentaje = (ventas_insertadas_total / NUM_VENTAS) * 100
            print(f"  ➡️ Progreso ventas: {ventas_insertadas_total}/{NUM_VENTAS} ({porcentaje:.1f}%)")

    if ventas_buffer:
        db.ventas.insert_many(ventas_buffer, ordered=False)
        ventas_insertadas_total += len(ventas_buffer)
        print(f"  ➡️ Progreso ventas: {ventas_insertadas_total}/{NUM_VENTAS} (100.0%)")

    print(f"  ✅ Proceso de ventas finalizado.\n")

    # 4. RESUMEN FINAL
    tiempo_total = time.time() - inicio_total
    print("=" * 50)
    print("🎉 ¡GENERACIÓN DE DATOS COMPLETADA!")
    print(f"⏱️  Tiempo total de ejecución: {tiempo_total:.2f} segundos")
    print(f"📊 Clientes en BD: {db.clientes.count_documents({})}")
    print(f"📦 Productos en BD: {db.productos.count_documents({})}")
    print(f"💰 Ventas en BD: {db.ventas.count_documents({})}")
    print("=" * 50)

    db.client.close()

if __name__ == "__main__":
    generar_datos()
