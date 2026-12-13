from nodo import Nodo

class ListaEnlazada:
    def __init__(self):
        self.cabeza = None

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_inicio(self, dato):
        nuevo = Nodo(dato)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo

    def insertar_final(self, dato):
        nuevo = Nodo(dato)

        if self.esta_vacia():
            self.cabeza = nuevo
            return

        actual = self.cabeza

        while actual.siguiente is not None:
            actual = actual.siguiente

        actual.siguiente = nuevo

    def insertar_posicion(self, dato, posicion):
        if posicion < 0:
            return False

        if posicion == 0:
            self.insertar_inicio(dato)
            return True

        nuevo = Nodo(dato)
        actual = self.cabeza
        contador = 0

        while actual is not None and contador < posicion - 1:
            actual = actual.siguiente
            contador += 1

        if actual is None:
            return False

        nuevo.siguiente = actual.siguiente
        actual.siguiente = nuevo
        return True

    def eliminar(self, dato):
        if self.esta_vacia():
            return False

        if self.cabeza.dato == dato:
            self.cabeza = self.cabeza.siguiente
            return True

        actual = self.cabeza

        while actual.siguiente is not None:
            if actual.siguiente.dato == dato:
                actual.siguiente = actual.siguiente.siguiente
                return True

            actual = actual.siguiente

        return False

    def buscar(self, dato):
        actual = self.cabeza

        while actual is not None:
            if actual.dato == dato:
                return True

            actual = actual.siguiente

        return False

    def obtener(self, posicion):
        if posicion < 0:
            return None

        actual = self.cabeza
        contador = 0

        while actual is not None:
            if contador == posicion:
                return actual.dato

            actual = actual.siguiente
            contador += 1

        return None

    def longitud(self):
        contador = 0
        actual = self.cabeza

        while actual is not None:
            contador += 1
            actual = actual.siguiente

        return contador

    def mostrar(self):
        actual = self.cabeza

        while actual is not None:
            print(actual.dato)
            actual = actual.siguiente