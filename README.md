# 🛒 Arquitectura de Datos con MongoDB Atlas - Sistema de Ventas

Proyecto integral de arquitectura de datos transaccional (OLTP) y analítica (OLAP) utilizando **MongoDB Atlas**, **Python (PyMongo)**, **Faker** y el **MongoDB Aggregation Framework**.

---

## 📁 Estructura del Repositorio

```text
├── .env                              # Variables de entorno (MONGO_URI)
├── .gitignore                        # Archivos y carpetas ignorados por git
├── conexion.py                       # Módulo y prueba de conexión a MongoDB Atlas
├── main.py                           # Orquestador principal CLI (interactivo o por parámetros)
├── requirements.txt                  # Dependencias de Python del proyecto
├── scripts/
│   ├── crear_estructura.py           # Fase 2: Creación de colecciones OLTP/OLAP e índices
│   ├── generar_datos_masivos.py      # Fase 3: Ingesta masiva con Faker (Batch Insert)
│   ├── transformar_oltp_a_olap.py    # Fase 4: Pipeline ETL con Aggregation Framework
│   ├── benchmarking_consultas.py     # Fase 5: Estrategia de indexación y benchmarking
│   └── bechmarking_consultas.py      # Alias de compatibilidad
├── docs/
│   └── INFORME_TECNICO.md            # Informe técnico completo del proyecto
└── data_lake/                        # Directorios para persistencia de datos (raw/processed/curated)
```

---

## 🚀 Requisitos e Instalación

1. **Clonar o abrir el proyecto en VS Code**:
   ```bash
   cd mongodb
   ```

2. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configurar la conexión a MongoDB Atlas**:
   Crear un archivo `.env` en la raíz con la cadena de conexión de tu cluster:
   ```env
   MONGO_URI="mongodb+srv://<usuario>:<password>@<cluster>.mongodb.net/?retryWrites=true&w=majority"
   ```

---

## 💻 Ejecución de las Fases

### Modo Interactivo (Recomendado)
Ejecuta el orquestador principal para ver el menú con todas las opciones:
```bash
python main.py
```

### Modo Directo por Argumentos
- **Ejecutar todo el pipeline secuencialmente**:
  ```bash
  python main.py --todo
  ```
- **Fase 1: Probar Conexión**:
  ```bash
  python main.py --fase 1
  # o directamente:
  python conexion.py
  ```
- **Fase 2: Crear Estructura e Índices**:
  ```bash
  python main.py --fase 2
  # o directamente:
  python scripts/crear_estructura.py
  ```
- **Fase 3: Generación Masiva de Datos**:
  ```bash
  python main.py --fase 3
  # o directamente:
  python scripts/generar_datos_masivos.py
  ```
- **Fase 4: Transformación ETL (OLTP → OLAP)**:
  ```bash
  python main.py --fase 4
  # o directamente:
  python scripts/transformar_oltp_a_olap.py
  ```
- **Fase 5: Benchmarking y Optimización**:
  ```bash
  python main.py --fase 5
  # o directamente:
  python scripts/benchmarking_consultas.py
  ```

---

## 📊 Resultados y Métricas Clave

- **Volumen Transaccional**:
  - Clientes: `5,000+`
  - Productos: `1,000+`
  - Ventas: `50,000+`
- **Volumen Analítico**:
  - `149,936+` documentos desnormalizados en `ventas_analiticas` (Modelo Estrella).
- **Rendimiento de Consultas**:
  - Latencia Promedio: `~392 ms`
  - Latencia Mínima: `208 ms` (Ventas mensuales)
  - Latencia Máxima: `783 ms` (Agrupación multifactorial segmento-ciudad)

Para el informe formal completo con diagramas Mermaid, justificaciones teóricas y comparativa temporal $O(N)$ vs $O(\log N)$, consulta [`docs/INFORME_TECNICO.md`](file:///c:/Users/Edwin/Documents/DIPLOMADO/MODULO%201/mongodb/docs/INFORME_TECNICO.md).
