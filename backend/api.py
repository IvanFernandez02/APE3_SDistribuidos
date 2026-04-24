"""
API Backend - Práctica 3: Sincronización y Concurrencia
Sistemas Distribuidos - UNL
Ejecutar: uvicorn api:app --reload --port 8003
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys, os

sys.path.insert(0, os.path.dirname(__file__))

import ejercicio1_mutex     as ej1
import ejercicio2_semaforos as ej2
import ejercicio3_prod_cons as ej3
import ejercicio4_lect_esc  as ej4
import ejercicio5_barrera   as ej5

app = FastAPI(title="Práctica 3 - Sincronización")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Práctica 3 - Sincronización y Concurrencia", "ejercicios": 5}

@app.get("/ejercicio/1")
def run_ej1():
    """Exclusión Mutua con Mutex - Taquilla de Cine"""
    return ej1.main()

@app.get("/ejercicio/2")
def run_ej2():
    """Semáforos de Conteo - Gimnasio"""
    return ej2.main()

@app.get("/ejercicio/3")
def run_ej3():
    """Productor-Consumidor - Panadería"""
    return ej3.main()

@app.get("/ejercicio/4")
def run_ej4():
    """Lectores-Escritores - Tablón de Notas"""
    return ej4.main()

@app.get("/ejercicio/5")
def run_ej5():
    """Barrera de Sincronización - Punto de Encuentro"""
    return ej5.main()

@app.get("/todos")
def run_all():
    """Ejecuta todos los ejercicios en secuencia"""
    return {
        "ejercicio_1_mutex":        ej1.main(),
        "ejercicio_2_semaforos":    ej2.main(),
        "ejercicio_3_prod_cons":    ej3.main(),
        "ejercicio_4_lect_esc":     ej4.main(),
        "ejercicio_5_barrera":      ej5.main(),
    }