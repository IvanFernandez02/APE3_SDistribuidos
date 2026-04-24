
import threading
import time
import random

N_HILOS = 5
log_eventos = []
fase2_inicio_times = []
fase1_fin_times = []
lock_log = threading.Lock()

# --- Variables de la barrera ---
contador   = 0
mtx_barrera    = threading.Lock()
var_cond_barrera = threading.Condition(mtx_barrera)

def llegar_a_barrera(id_hilo):
    global contador
    with var_cond_barrera:
        contador += 1
        with lock_log:
            log_eventos.append(f"  🏃 Hilo {id_hilo}: llegó a la barrera (contador={contador}/{N_HILOS})")

        if contador == N_HILOS:
            with lock_log:
                log_eventos.append(f"  🔔 Hilo {id_hilo}: ES EL ÚLTIMO — despertando a todos!")
            var_cond_barrera.notify_all()
        else:
            while contador < N_HILOS:
                var_cond_barrera.wait()

def trabajador(id_hilo):
    # --- FASE 1 ---
    tiempo_fase1 = random.uniform(0.05, 0.3)
    with lock_log:
        log_eventos.append(f"  🔧 Hilo {id_hilo}: iniciando Fase 1 (durará {tiempo_fase1:.2f}s)...")
    time.sleep(tiempo_fase1)

    fase1_fin_times.append((id_hilo, time.time()))
    with lock_log:
        log_eventos.append(f"  ✅ Hilo {id_hilo}: Fase 1 completada — esperando en barrera...")

    # --- BARRERA ---
    llegar_a_barrera(id_hilo)

    # --- FASE 2 ---
    fase2_inicio_times.append((id_hilo, time.time()))
    with lock_log:
        log_eventos.append(f"  🚀 Hilo {id_hilo}: iniciando Fase 2")
    time.sleep(random.uniform(0.02, 0.1))
    with lock_log:
        log_eventos.append(f"  🏁 Hilo {id_hilo}: Fase 2 completada")

def main():
    global contador, log_eventos, fase2_inicio_times, fase1_fin_times
    contador = 0
    log_eventos = []
    fase2_inicio_times = []
    fase1_fin_times = []

    print(f"[Barrera] {N_HILOS} hilos con Fase1→Barrera→Fase2...")

    hilos = [threading.Thread(target=trabajador, args=(i+1,)) for i in range(N_HILOS)]
    inicio = time.time()
    for t in hilos: t.start()
    for t in hilos: t.join()
    fin = time.time()

    for linea in log_eventos:
        print(linea)

    # Verificar: ningún hilo inició Fase2 antes de que TODOS terminen Fase1
    max_fase1_fin = max(t for _, t in fase1_fin_times)
    min_fase2_ini = min(t for _, t in fase2_inicio_times)
    barrera_efectiva = min_fase2_ini >= max_fase1_fin - 0.001  # margen de 1ms

    resultado = "✅ CORRECTO" if barrera_efectiva else "❌ ERROR"

    print(f"\n--- RESULTADO EJERCICIO 5: BARRERA ---")
    print(f"  Fin último hilo en Fase1    : {max_fase1_fin - inicio:.3f}s")
    print(f"  Inicio primero en Fase2     : {min_fase2_ini - inicio:.3f}s")
    print(f"  Ninguno saltó la barrera    : {resultado}")
    print(f"  Tiempo total                : {fin - inicio:.2f}s")

    return {
        "barrera_efectiva": barrera_efectiva,
        "correcto": barrera_efectiva,
        "tiempo": round(fin - inicio, 2),
        "log": log_eventos
    }

if __name__ == "__main__":
    main()