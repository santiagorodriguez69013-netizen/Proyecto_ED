from estructuras.nodo import Nodo


class Cola:
    """Cola: el primero en entrar es el primero en salir."""

    def __init__(self):
        self._frente = None
        self._final = None
        self._tamano = 0

    # O(1): agrega al final usando la referencia _final.
    def encolar(self, dato):
        """Agrega un dato al final de la cola."""
        nuevo = Nodo(dato)
        if self._final is None:
            self._frente = nuevo
        else:
            self._final.siguiente = nuevo
        self._final = nuevo
        self._tamano += 1

    # O(1): sirve para devolver un dato a su lugar al deshacer.
    def encolar_al_frente(self, dato):
        """Agrega un dato al frente de la cola."""
        nuevo = Nodo(dato)
        nuevo.siguiente = self._frente
        self._frente = nuevo
        if self._final is None:
            self._final = nuevo
        self._tamano += 1

    # O(1)
    def desencolar(self):
        """Saca y retorna el dato del frente. Retorna None si esta vacia."""
        if self._frente is None:
            return None
        dato = self._frente.dato
        self._frente = self._frente.siguiente
        if self._frente is None:
            self._final = None
        self._tamano -= 1
        return dato

    # O(1)
    def frente(self):
        """Retorna el dato del frente sin sacarlo. None si esta vacia."""
        if self._frente is None:
            return None
        return self._frente.dato

    # O(1)
    def esta_vacia(self):
        """Indica si la cola no tiene datos."""
        return self._frente is None

    # O(n): puede tener que recorrer toda la cola.
    def eliminar(self, dato):
        """Elimina la primera coincidencia de dato. Retorna True si lo encontro."""
        anterior = None
        actual = self._frente
        while actual is not None:
            if actual.dato == dato:
                if anterior is None:
                    self._frente = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                if actual is self._final:
                    self._final = anterior
                self._tamano -= 1
                return True
            anterior = actual
            actual = actual.siguiente
        return False

    # O(n)
    def mostrar(self):
        """Imprime los datos del frente al final."""
        if self._frente is None:
            print("  (vacia)")
            return
        actual = self._frente
        while actual is not None:
            print(" ", actual.dato)
            actual = actual.siguiente

    # O(1)
    def __len__(self):
        return self._tamano