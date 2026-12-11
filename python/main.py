import threading

from hilo_proceso import HiloProceso
##equivalente a import Thread


def main():
    print(f"Inicio {threading.current_thread().name}")
    ##run_ejemplo_1()
    ##run_ejemplo_2()
    run_ejemplo_3()

def run_ejemplo_1():
    print("Ejemplo 1")
    hilo = HiloProceso("ProcesoA")
    hilo.start()
    print("Continua el hilo principal")

def run_ejemplo_2():
    print("Ejemplo 2")
    hilo_A = HiloProceso("ProcesoA")
    hilo_B = HiloProceso("ProcesoB")
    hilo_A.start()
    hilo_B.start()

def run_ejemplo_3():
    print("Ejemplo 3")




if(__name__ == "__main__"):
    main()