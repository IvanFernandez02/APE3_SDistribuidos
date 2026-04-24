import threading
import time

N_HILOS = 5
M_VENTAS = 1_000_000

boletos_vendidos = 0
mutex = threading.Lock()
log = []

def ejecutar_venta(id_hilo):
    global boletos_vendidos
    for _ in range (M_VENTAS):
        with mutex:
            boletos_vendidos +=1


def main():
    global boletos_vendidos
    boletos_vendidos = 0
    hilos = []


    print(f"[MUTEX] Iniciando {N_HILOS} hilos, cada uno vendera {M_VENTAS:,} boletos")
    inicio = time.time()

    for i in range (N_HILOS):
        t = threading.Thread(target=ejecutar_venta, args=(i,))
        hilos.append(t)
        t.start()

    for t in hilos:
        t.join()

    fin = time.time()
    esperado = N_HILOS * M_VENTAS
    resultado = "CORRECTO" if boletos_vendidos == esperado else "ERROR (Condicion de carrera)"


    print(f"\n--- RESULTADO EJERCICIO 1: MUTEX ---")
    print(f" Ventas esperadas: {esperado:,}")
    print(f" Ventas obtenidas: {boletos_vendidos:,}")
    print(f" Verificacion: {resultado}")
    print(f" Tiempo transcurrido: {fin-inicio:.4f} segundos")
    print(f" Sin mutex, el contador seria inconsistente debido a condiciones de carrera")

    return {
        "ventas_esperadas": esperado,
        "ventas_obtenidas": boletos_vendidos,
        "correcto": boletos_vendidos == esperado,
        "tiempo": round(fin-inicio,4)   
    }

if __name__ == "__main__":
    resultado = main()
    


