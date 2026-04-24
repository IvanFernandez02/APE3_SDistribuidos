
import threading
import time
import random

N_LECTORES = 5
N_ESCRITORES = 2
log_eventos = []
accesos_log = []  # Para verificar patrón correcto

cant_lectores = 0
mutex_lectores = threading.Lock()
sem_escritor = threading.Semaphore(1)
lock_log = threading.Lock()

def lector(id_lector):
    global cant_lectores

    # --- SECCIÓN DE ENTRADA ---
    with mutex_lectores:
        cant_lectores += 1
        if cant_lectores == 1:
            sem_escritor.acquire()  # Primer lector bloquea escritores

    tiempo_lectura = random.uniform(0.05, 0.15)
    with lock_log:
        log_eventos.append(f"  📖 Lector  {id_lector}: LEYENDO  (lectores activos={cant_lectores})")
        accesos_log.append(("L", id_lector, "start"))

    time.sleep(tiempo_lectura)  # Sección crítica compartida

    with lock_log:
        accesos_log.append(("L", id_lector, "end"))

    # --- SECCIÓN DE SALIDA ---
    with mutex_lectores:
        cant_lectores -= 1
        if cant_lectores == 0:
            sem_escritor.release()  # Último lector libera escritores
    with lock_log:
        log_eventos.append(f"  📖 Lector  {id_lector}: terminó lectura")

def escritor(id_escritor):
    with lock_log:
        log_eventos.append(f"  ✏️  Escritor {id_escritor}: esperando turno...")

    sem_escritor.acquire()  # Escritor pide acceso exclusivo

    with lock_log:
        log_eventos.append(f"  ✏️  Escritor {id_escritor}: ESCRIBIENDO (exclusivo)")
        accesos_log.append(("W", id_escritor, "start"))

    time.sleep(random.uniform(0.1, 0.2))  # Sección crítica exclusiva

    with lock_log:
        accesos_log.append(("W", id_escritor, "end"))
        log_eventos.append(f"  ✏️  Escritor {id_escritor}: terminó escritura")

    sem_escritor.release()

def verificar_patron(log):
    """Verifica que nunca haya un escritor activo junto con otro hilo."""
    activos = set()
    for tipo, id_, estado in log:
        if estado == "start":
            activos.add((tipo, id_))
        else:
            activos.discard((tipo, id_))
        escritores_activos = {x for x in activos if x[0] == "W"}
        if len(escritores_activos) > 0 and len(activos) > 1:
            return False
    return True

def main():
    global cant_lectores, log_eventos, accesos_log
    cant_lectores = 0
    log_eventos = []
    accesos_log = []

    print(f"[Lect-Esc] {N_LECTORES} lectores, {N_ESCRITORES} escritores...")

    hilos = []
    for i in range(N_LECTORES):
        hilos.append(threading.Thread(target=lector, args=(i+1,)))
    for i in range(N_ESCRITORES):
        hilos.append(threading.Thread(target=escritor, args=(i+1,)))

    random.shuffle(hilos)
    inicio = time.time()
    for t in hilos: t.start()
    for t in hilos: t.join()
    fin = time.time()

    for linea in log_eventos:
        print(linea)

    patron_correcto = verificar_patron(accesos_log)
    resultado = "✅ CORRECTO" if patron_correcto else "❌ ERROR"

    print(f"\n--- RESULTADO EJERCICIO 4: LECTORES-ESCRITORES ---")
    print(f"  Patrón de acceso correcto : {resultado}")
    print(f"  (Escritores exclusivos, lectores concurrentes)")
    print(f"  Tiempo                    : {fin - inicio:.2f}s")

    return {
        "correcto": patron_correcto,
        "tiempo": round(fin - inicio, 2),
        "log": log_eventos
    }

if __name__ == "__main__":
    main()