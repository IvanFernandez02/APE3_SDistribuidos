# APE 3 — Sincronización de Hilos

Proyecto de la asignatura **Sistemas Distribuidos** que demuestra los patrones clásicos de sincronización entre hilos usando Python y una interfaz web interactiva.

## Ejercicios implementados

| # | Patrón | Descripción |
|---|--------|-------------|
| 1 | **Mutex** | Venta concurrente de boletos con bloqueo exclusivo |
| 2 | **Semáforos** | Gimnasio con capacidad limitada de máquinas |
| 3 | **Productor-Consumidor** | Panadería con vitrina de capacidad finita |
| 4 | **Lectores-Escritores** | Acceso concurrente con prioridad a lectores |
| 5 | **Barrera** | Sincronización de fases entre múltiples hilos |

## Estructura

```
APE 3/
├── backend/
│   ├── api.py                    # API REST con FastAPI
│   ├── ejercicio1_mutex.py
│   ├── ejercicio2_semaforos.py
│   ├── ejercicio3_prod_cons.py
│   ├── ejercicio4_lect_esc.py
│   └── ejercicio5_barrera.py
└── frontend/
    └── index.html                # Interfaz web (sin dependencias)
```

## Requisitos

- Python 3.10+
- FastAPI
- Uvicorn

```bash
pip install fastapi uvicorn
```

## Ejecución

**1. Iniciar el backend:**

```bash
cd backend
uvicorn api:app --reload --port 8003
```

**2. Abrir el frontend:**

Abre `frontend/index.html` directamente en el navegador.  
La API estará disponible en `http://127.0.0.1:8003`.
