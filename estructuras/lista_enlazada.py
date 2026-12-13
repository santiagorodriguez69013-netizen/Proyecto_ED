from estructuras.nodo import Nodo


class ListaEnlazada:
    """Lista enlazada simple. Guarda la cabeza (primer nodo) y la cola (ultimo nodo)."""

    def __init__(self):
        self._cabeza = None
        self._cola = None
        self._tamano = 0

    # O(1)
    def obtener_cabeza(self):
        """Retorna el primer nodo (None si la lista esta vacia)."""
        return self._cabeza

    # O(1): solo cambia la cabeza.
    def insertar_inicio(self, dato):
        """Agrega un dato al inicio."""
        nuevo = Nodo(dato)
        nuevo.siguiente = self._cabeza
        self._cabeza = nuevo
        if self._cola is None:
            self._cola = nuevo
        self._tamano += 1

    # O(1): usa la referencia al ultimo nodo, no recorre la lista.
    def insertar_final(self, dato):
        """Agrega un dato al final."""
        nuevo = Nodo(dato)
        if self._cola is None:
            self._cabeza = nuevo
        else:
            self._cola.siguiente = nuevo
        self._cola = nuevo
        self._tamano += 1

    # O(n): puede recorrer hasta la posicion.
    def insertar_en(self, pos, dato):
        """Inserta en la posicion pos (de 0 hasta len). Lanza IndexError si no existe."""
        if pos < 0 or pos > self._tamano:
            raise IndexError("Posicion invalida")
        if pos == 0:
            self.insertar_inicio(dato)
        elif pos == self._tamano:
            self.insertar_final(dato)
        else:
            anterior = self._cabeza
            for _ in range(pos - 1):
                anterior = anterior.siguiente
            nuevo = Nodo(dato)
            nuevo.siguiente = anterior.siguiente
            anterior.siguiente = nuevo
            self._tamano += 1

    # O(n): busca la primera coincidencia.
    def eliminar(self, dato):
        """Elimina la primera coincidencia. Retorna False si no esta."""
        anterior = None
        actual = self._cabeza
        while actual is not None:
            if actual.dato == dato:
                if anterior is None:
                    self._cabeza = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                if actual is self._cola:
                    self._cola = anterior
                self._tamano -= 1
                return True
            anterior = actual
            actual = actual.siguiente
        return False

    # O(n)
    def buscar(self, dato):
        """Retorna la posicion del dato o -1 si no esta."""
        actual = self._cabeza
        posicion = 0
        while actual is not None:
            if actual.dato == dato:
                return posicion
            actual = actual.siguiente
            posicion += 1
        return -1

    # O(n)
    def obtener(self, pos):
        """Retorna el dato en la posicion pos. Lanza IndexError si no es valida."""
        if pos < 0 or pos >= self._tamano:
            raise IndexError("Posicion invalida")
        actual = self._cabeza
        for _ in range(pos):
            actual = actual.siguiente
        return actual.dato

    # O(1)
    def esta_vacia(self):
        """Indica si la lista no tiene elementos."""
        return self._cabeza is None

    # O(1)
    def __len__(self):
        return self._tamano

    # O(n)
    def mostrar(self):
        """Imprime un elemento por linea."""
        actual = self._cabeza
        while actual is not None:
            print(" ", actual.dato)
            actual = actual.siguiente

    # O(n)
    def __str__(self):
        if self._cabeza is None:
            return "(lista vacia)"
        texto = ""
        actual = self._cabeza
        while actual is not None:
            texto += str(actual.dato)
            if actual.siguiente is not None:
                texto += " -> "
            actual = actual.siguiente
        return texto