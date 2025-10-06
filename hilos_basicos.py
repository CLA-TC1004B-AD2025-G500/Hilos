import threading
import time

def imprimir_mensaje(mensaje, retraso):
    for i in range(5):
        time.sleep(retraso)
        print(mensaje)

# Creación de hilos
hilo1 = threading.Thread(target=imprimir_mensaje, args=("Hola desde el Hilo 1", 1))
hilo2 = threading.Thread(target=imprimir_mensaje, args=("Hola desde el Hilo 2", 1.5))

# Iniciar hilos
hilo1.start()
hilo2.start()

# Esperar a que los hilos terminen
hilo1.join()
hilo2.join()

print("Ejecución completada.")