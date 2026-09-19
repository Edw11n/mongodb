import os
import sys
import argparse
import time

# Asegurar soporte UTF-8 en consolas Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

from conexion import conectar_mongodb
from scripts.crear_estructura import crear_estructura_ventas
from scripts.generar_datos_masivos import generar_datos
from scripts.transformar_oltp_a_olap import transformar_datos
from scripts.benchmarking_consultas import ejecutar_benchmark

def banner():
    print("=" * 75)
    print(" 🚀 ARQUITECTURA DE DATOS CON MONGODB ATLAS - SISTEMA DE VENTAS")
    print("=" * 75)

def ejecutar_fase_1():
    banner()
    print("\n--- [FASE 1] Configuración y Prueba de Conexión ---")
    client, db = conectar_mongodb()
    if client:
        print(f"📊 Colecciones actuales en '{db.name}': {db.list_collection_names()}")
        client.close()
        print("🔒 Conexión validada y cerrada correctamente.")
    else:
        print("❌ Falló la conexión. Revisa tus credenciales en el archivo .env")

def ejecutar_fase_2():
    banner()
    print("\n--- [FASE 2] Modelo de Datos OLTP/OLAP (Estructura e Índices) ---")
    crear_estructura_ventas()

def ejecutar_fase_3():
    banner()
    print("\n--- [FASE 3] Ingesta y Generación Masiva de Datos ---")
    generar_datos()

def ejecutar_fase_4():
    banner()
    print("\n--- [FASE 4] Transformación ETL (OLTP -> OLAP Modelo Estrella) ---")
    transformar_datos()

def ejecutar_fase_5():
    banner()
    print("\n--- [FASE 5] Benchmarking y Optimización de Consultas ---")
    ejecutar_benchmark()

def ejecutar_todo():
    banner()
    print("\n🔄 EJECUTANDO PIPELINE COMPLETO DE ARQUITECTURA DE DATOS...\n")
    inicio = time.time()
    
    print("\n>>> FASE 1: Conexión")
    client, db = conectar_mongodb()
    if not client:
        print("❌ Deteniendo pipeline: No se pudo conectar a Atlas.")
        return
    client.close()

    print("\n>>> FASE 2: Creación de Estructura")
    crear_estructura_ventas()

    print("\n>>> FASE 3: Generación Masiva")
    generar_datos()

    print("\n>>> FASE 4: Transformación ETL")
    transformar_datos()

    print("\n>>> FASE 5: Benchmarking")
    ejecutar_benchmark()

    tiempo_total = time.time() - inicio
    print("\n" + "=" * 75)
    print(f"🎉 PIPELINE COMPLETO FINALIZADO EN {tiempo_total:.2f} SEGUNDOS")
    print("=" * 75)

def menu_interactivo():
    while True:
        banner()
        print("Selecciona una opción para ejecutar:")
        print("  1. Fase 1: Probar Conexión con MongoDB Atlas")
        print("  2. Fase 2: Crear Estructura de Colecciones e Índices (OLTP/OLAP)")
        print("  3. Fase 3: Generar Datos Masivos (Faker - Clientes, Productos, Ventas)")
        print("  4. Fase 4: Ejecutar Pipeline ETL (OLTP -> OLAP con Aggregation)")
        print("  5. Fase 5: Ejecutar Benchmarking de Consultas Analíticas")
        print("  6. Ejecutar TODAS las Fases en Secuencia")
        print("  0. Salir")
        print("=" * 75)

        opcion = input("👉 Ingresa tu opción [0-6]: ").strip()

        if opcion == "1":
            ejecutar_fase_1()
        elif opcion == "2":
            ejecutar_fase_2()
        elif opcion == "3":
            ejecutar_fase_3()
        elif opcion == "4":
            ejecutar_fase_4()
        elif opcion == "5":
            ejecutar_fase_5()
        elif opcion == "6":
            ejecutar_todo()
        elif opcion == "0":
            print("\n👋 ¡Hasta luego!")
            break
        else:
            print("⚠️ Opción inválida. Intenta nuevamente.")

        input("\nPresiona ENTER para continuar...")

def main():
    parser = argparse.ArgumentParser(description="Orquestador del Proyecto de Arquitectura de Datos con MongoDB Atlas")
    parser.add_argument("--fase", type=int, choices=[1, 2, 3, 4, 5], help="Número de la fase a ejecutar (1 a 5)")
    parser.add_argument("--todo", action="store_true", help="Ejecutar todas las fases en secuencia")

    args = parser.parse_args()

    if args.todo:
        ejecutar_todo()
    elif args.fase == 1:
        ejecutar_fase_1()
    elif args.fase == 2:
        ejecutar_fase_2()
    elif args.fase == 3:
        ejecutar_fase_3()
    elif args.fase == 4:
        ejecutar_fase_4()
    elif args.fase == 5:
        ejecutar_fase_5()
    else:
        menu_interactivo()

if __name__ == "__main__":
    main()
