import threading
import queue
import time

def trabajador(cola):
    nombre = threading.current_thread().name
    
    # RUNNING
    print(f"[{nombre}] Estado: RUNNING - Listo para trabajar.")

    # TIMED WAITING
    print(f"[{nombre}] Estado: TIMED WAITING - Preparando herramientas (2s)...")
    time.sleep(2)

    # WAITING (Bloqueo por cola vacía)
    print(f"[{nombre}] Estado: WAITING - La cola está vacía. Esperando datos...")
    dato = cola.get() # Aquí el hilo se pausa indefinidamente hasta que reciba algo
    
    print(f"[{nombre}] Dato recibido: '{dato}'. Procesando...")
    
    # TERMINATED
    print(f"[{nombre}] Estado: TERMINATED - Tarea finalizada.")


mi_cola = queue.Queue()

# NEW
hilo_obrero = threading.Thread(target=trabajador, args=(mi_cola,), name="Obrero")
print("[Main] Estado: NEW - Hilo creado.")

# RUNNABLE
hilo_obrero.start()
print("[Main] Estado: RUNNABLE - Hilo iniciado.")

# Pausamos el principal para ver cómo el obrero se queda en WAITING
time.sleep(5)

print("[Main] Agregando 'Pedido #1' a la cola para despertar al hilo.")
mi_cola.put("Pedido #1")

hilo_obrero.join()
print("[Main] Proceso finalizado.")