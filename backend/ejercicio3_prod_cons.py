
import threading
import time
import random
from collections import deque

CAPACIDAD_VITRINA = 10
N_PANES_TOTALES = 20
log_eventos = []
panes_producidos = []
panes_consumidos = []

class Semaforo:
    def __init__(self, valor):
        self.contador = valor
        self.cond = threading.Condition(threading.Lock())

    def esperar(self):
        with self.cond:
            while self.contador == 0:
                self.cond.wait()
            self.contador -= 1

    def senial(self):
        with self.cond:
            self.contador += 1
            self.cond.notify()

espacios_vacios = Semaforo(CAPACIDAD_VITRINA)
panes_listos   = Semaforo(0)
mutex_vitrina  = threading.Lock()
vitrina        = deque()

def panadero():
    for i in range(1, N_PANES_TOTALES + 1):
        time.sleep(random.uniform(0.01, 0.05))  # tiempo de horneado
        pan = f"Pan#{i}"
        panes_producidos.append(pan)
        log_eventos.append(f"  🥖 Panadero: horneó {pan}")

        espacios_vacios.esperar()          # ¿Cabe en vitrina?
        with mutex_vitrina:                # Sección crítica
            vitrina.append(pan)
            log_eventos.append(f"  🏪 Panadero: puso {pan} en vitrina (vitrina={len(vitrina)})")
        panes_listos.senial()              # Avisa al cliente

def cliente():
    for _ in range(N_PANES_TOTALES):
        panes_listos.esperar()             # ¿Hay pan?
        with mutex_vitrina:                # Sección crítica
            pan = vitrina.popleft()
            log_eventos.append(f"  🛒 Cliente: tomó {pan} de vitrina (vitrina={len(vitrina)})")
        espacios_vacios.senial()           # Avisa al panadero
        panes_consumidos.append(pan)
        time.sleep(random.uniform(0.01, 0.03))  # tiempo de consumo

def main():
    global log_eventos, panes_producidos, panes_consumidos
    log_eventos = []
    panes_producidos = []
    panes_consumidos = []
    vitrina.clear()

    print(f"[Prod-Cons] Vitrina cap={CAPACIDAD_VITRINA}, produciendo {N_PANES_TOTALES} panes...")

    t_panadero = threading.Thread(target=panadero)
    t_cliente  = threading.Thread(target=cliente)

    inicio = time.time()
    t_panadero.start()
    t_cliente.start()
    t_panadero.join()
    t_cliente.join()
    fin = time.time()

    for linea in log_eventos[:20]:
        print(linea)
    if len(log_eventos) > 20:
        print(f"  ... ({len(log_eventos)-20} eventos más)")

    todos_consumidos = sorted(panes_producidos) == sorted(panes_consumidos)
    resultado = "✅ CORRECTO" if todos_consumidos else "❌ ERROR"

    print(f"\n--- RESULTADO EJERCICIO 3: PRODUCTOR-CONSUMIDOR ---")
    print(f"  Panes producidos  : {len(panes_producidos)}")
    print(f"  Panes consumidos  : {len(panes_consumidos)}")
    print(f"  Todos consumidos  : {resultado}")
    print(f"  Vitrina al final  : {len(vitrina)} ítems (debe ser 0)")
    print(f"  Tiempo            : {fin - inicio:.2f}s")

    return {
        "producidos": len(panes_producidos),
        "consumidos": len(panes_consumidos),
        "correcto": todos_consumidos,
        "vitrina_final": len(vitrina),
        "tiempo": round(fin - inicio, 2),
        "log": log_eventos
    }

if __name__ == "__main__":
    main()