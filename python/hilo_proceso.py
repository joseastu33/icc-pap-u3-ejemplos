import threading
import time


class HiloProceso(threading.Thread):
    
    def __init__(self, nombre): ##self = this, solo pongo self para usar el self dentro del metodo pero no lo paso como argumento
        self.nombre = nombre
        super().__init__(name=nombre) ##para llamar el constructor del padre es super().__init__
    
    def run(self):
        for i in range(1,6):
            print(f"{self.name} ejecuta paso {i}")
            time.sleep(0.3)