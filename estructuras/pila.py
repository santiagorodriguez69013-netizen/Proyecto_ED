from estructuras.nodo import Nodo

class Pila:
    def __init__(self):
        self.tope = None
        self.cantidad = 0

    def apilar(self, dato):
        nuevo = Nodo(dato)
        nuevo.siguiente = self.tope
        self.tope = nuevo
        self.cantidad += 1

    def desapilar(self):
        if self.tope is None:
            raise IndexError("Pila vacía")
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        self.cantidad -= 1

        return dato


    def cima(self):
        if self.tope is None:
            raise IndexError("Pila Vacía")
        

        return self.tope.dato


    def esta_vacia(self):
        return self.tope is None

    
    def __len__(self):
        return self.cantidad