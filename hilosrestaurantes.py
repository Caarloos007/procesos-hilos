import threading
import time

total_pedidos = 0
lock = threading.Lock()


def pedido(nombre, precio):
    global total_pedidos
    print("Pedido de " + nombre)
    time.sleep(2)
    print("Pedido de " + nombre + " terminado")

    with lock:
        total_pedidos += 1

pedidos = [("Pepe",10), ("Luis",15), ("Maria",20), ("Juan",25), ("Carlos",30)]
hilos = []
for nombre, precio in pedidos:
    hilo = threading.Thread(target=pedido, args=(nombre,precio))
    hilos.append(hilo)
    hilo.start()

for hilo in hilos:
    hilo.join()

print("Total de pedidos: " + str(total_pedidos))