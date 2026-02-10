import threading
import queue
import time

def trabajador(cola_pedidos):
    nombre = threading.current_thread().name
    
    # RUNNING: El hilo comienza su ejecución activa
    print(f"[{nombre}] Estado: RUNNING - Iniciando jornada laboral.")

    # TIMED WAITING: Pausa con tiempo definido (simulando preparación)
    print(f"[{nombre}] Estado: TIMED WAITING - Preparando estación de trabajo (2s)...")
    time.sleep(2)

    try:
        # TIMED WAITING (con Timeout): Espera el dato, pero solo por 3 segundos
        print(f"[{nombre}] Estado: TIMED WAITING - Esperando pedido en la cola (máx. 3s)...")
        pedido = cola_pedidos.get(timeout=3)
        
        # Si llega el dato antes de los 3s, vuelve a RUNNING
        print(f"[{nombre}] Pedido '{pedido}' recibido. Procesando...")
        time.sleep(1) # Simulando tiempo de proceso
        
    except queue.Empty:
        # Si pasan los 5s sin datos, el hilo se termina.
        print(f"[{nombre}] Estado: TIMED WAITING agotado")

    # TERMINATED: El hilo finaliza su función
    print(f"[{nombre}] Estado: TERMINATED - Hilo finalizado.")


if __name__ == "__main__":
    # Creamos la cola de comunicación
    buzon_pedidos = queue.Queue()

    # NEW: Se crea el objeto, pero el hilo no existe en el sistema aún
    obrero = threading.Thread(target=trabajador, args=(buzon_pedidos,), name="Obrero-1")
    print(f"[Main] Estado: NEW - Objeto creado.")

    #  RUNNABLE: Se envía a la cola de ejecución del Sistema Operativo
    obrero.start()
    print(f"[Main] Estado: RUNNABLE - Hilo lanzado.")

    # Posible modificación , para la comprabación de excepciones.
    # Si quieres que el obrero reciba el pedido, coloca un tiempo menor a 3 en el sleep de abajo.
    # Si quieres que el obrero se rinda (Timed Waiting agotado), coloca un tiempo mayor a 3.
    tiempo_de_espera_del_jefe = 6
    
    print(f"[Main] El jefe enviará el pedido en {tiempo_de_espera_del_jefe} segundos...")
    time.sleep(tiempo_de_espera_del_jefe)

    print("[Main] Enviando 'Pedido Especial' al buzón.")
    buzon_pedidos.put("Pedido Especial")

    # Esperamos a que el hilo termine para cerrar el programa limpiamente
    obrero.join()
    print("[Main] Programa terminado.")
