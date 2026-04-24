
import threading
import time
import random

N_MAQUINAS = 3
N_ATLETAS = 8
recursos_en_uso = 0
maximo_alcanzado = 0
lock_monitor = threading.Lock()
log_eventos = []

class MiSemaforo:
    def __init__(self, valor):
        self.contador = valor
        self.cerrojo = threading.Lock()
        self.cola_espera = threading.Condition(self.cerrojo)

    def esperar(self):
        with self.cola_espera:
            while self.contador == 0:
                self.cola_espera.wait()
            self.contador -= 1

    def senial(self):
        with self.cola_espera:
            self.contador += 1
            self.cola_espera.notify()

semaforo_maquinas = MiSemaforo(N_MAQUINAS)

def atleta(id_atleta):
    global recursos_en_uso, maximo_alcanzado

    log_eventos.append(f"  Atleta {id_atleta:2d}: esperando máquina...")
    semaforo_maquinas.esperar()

    with lock_monitor:
        recursos_en_uso += 1
        if recursos_en_uso > maximo_alcanzado:
            maximo_alcanzado = recursos_en_uso

    log_eventos.append(f"  Atleta {id_atleta:2d}: 🏋️  usando máquina (en uso: {recursos_en_uso})")
    tiempo_ejercicio = random.uniform(0.05, 0.2)
    time.sleep(tiempo_ejercicio)

    with lock_monitor:
        recursos_en_uso -= 1

    semaforo_maquinas.senial()
    log_eventos.append(f"  Atleta {id_atleta:2d}: ✅ terminó, liberó máquina (en uso: {recursos_en_uso})")

def main():
    global recursos_en_uso, maximo_alcanzado, log_eventos
    recursos_en_uso = 0
    maximo_alcanzado = 0
    log_eventos = []

    print(f"[Semáforo] Gimnasio con {N_MAQUINAS} máquinas y {N_ATLETAS} atletas...")

    hilos = [threading.Thread(target=atleta, args=(i+1,)) for i in range(N_ATLETAS)]
    inicio = time.time()
    for t in hilos: t.start()
    for t in hilos: t.join()
    fin = time.time()

    for linea in log_eventos:
        print(linea)

    resultado = "✅ CORRECTO" if maximo_alcanzado <= N_MAQUINAS else "❌ ERROR"
    print(f"\n--- RESULTADO EJERCICIO 2: SEMÁFOROS ---")
    print(f"  Máquinas disponibles      : {N_MAQUINAS}")
    print(f"  Máximo uso simultáneo     : {maximo_alcanzado}")
    print(f"  Nunca supera {N_MAQUINAS} máquinas   : {resultado}")
    print(f"  Tiempo                    : {fin - inicio:.2f}s")

    return {
        "max_permitido": N_MAQUINAS,
        "max_alcanzado": maximo_alcanzado,
        "correcto": maximo_alcanzado <= N_MAQUINAS,
        "tiempo": round(fin - inicio, 2),
        "log": log_eventos
    }

if __name__ == "__main__":
    main()