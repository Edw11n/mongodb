"""
Script de compatibilidad para evitar errores por erratas tipográficas.
Redirige la ejecución a scripts/benchmarking_consultas.py
"""
import sys
import os

# Asegurar que el directorio de scripts esté en el path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from benchmarking_consultas import ejecutar_benchmark

if __name__ == "__main__":
    ejecutar_benchmark()
