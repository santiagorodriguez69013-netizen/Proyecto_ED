from nodo import Nodo

class Colas:
    def __init__(self):
        self.frente = None
        self.final = None

    def encolar(self, dato):
        nuevo = Nodo(dato)

        if self.final is None:
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

    def desencolar(self):
        if self.frente is None:
            return None

        dato = self.frente.dato
        self.frente = self.frente.siguiente

        if self.frente is None:
            self.final = None

        return dato

    def esta_vacia(self):
        return self.frente is None

    def mostrar(self):
        actual = self.frente

        while actual is not None:
            print(actual.dato)
            actual = actual.siguiente

class ColaPrioridad:
    def __init__(self):
        self.urgentes = Colas()
        self.normales = Colas()

    def encolar(self, dato, urgente=False):
        if urgente:
            self.urgentes.encolar(dato)
            print("Pedido urgente agregado")
        else:
            self.normales.encolar(dato)
            print("Pedido normal agregado")

    def desencolar(self):
        if not self.urgentes.esta_vacia():
            return self.urgentes.desencolar()

        return self.normales.desencolar()

    def mostrar(self):
        print("PEDIDOS URGENTES:")
        self.urgentes.mostrar()

        print("PEDIDOS NORMALES:")
        self.normales.mostrar()