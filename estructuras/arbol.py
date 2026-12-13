class NodoArbol:
    def __init__(self, dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None

class ArbolBST:
    def __init__(self):
        self.raiz = None

    def insertar(self, dato):
        if self.raiz is None:
            self.raiz = NodoArbol(dato)
        else:
            self._insertar(self.raiz, dato)

    def _insertar(self, actual, dato):
        if dato < actual.dato:
            if actual.izquierda is None:
                actual.izquierda = NodoArbol(dato)
            else:
                self._insertar(actual.izquierda, dato)

        elif dato > actual.dato:
            if actual.derecha is None:
                actual.derecha = NodoArbol(dato)
            else:
                self._insertar(actual.derecha, dato)

    def buscar(self, dato):
        actual = self.raiz

        while actual is not None:
            if dato == actual.dato:
                return True
            elif dato < actual.dato:
                actual = actual.izquierda
            else:
                actual = actual.derecha

        return False

    def eliminar(self, dato):
        self.raiz = self._eliminar(self.raiz, dato)

    def _eliminar(self, actual, dato):
        if actual is None:
            return None

        if dato < actual.dato:
            actual.izquierda = self._eliminar(
                actual.izquierda, dato
            )

        elif dato > actual.dato:
            actual.derecha = self._eliminar(
                actual.derecha, dato
            )
        else:
            if actual.izquierda is None and actual.derecha is None:
                return None

            if actual.izquierda is None:
                return actual.derecha

            if actual.derecha is None:
                return actual.izquierda

            sucesor = actual.derecha

            while sucesor.izquierda is not None:
                sucesor = sucesor.izquierda

            actual.dato = sucesor.dato

            actual.derecha = self._eliminar(
                actual.derecha, sucesor.dato
            )

        return actual

    def minimo(self):
        if self.raiz is None:
            return None

        actual = self.raiz

        while actual.izquierda is not None:
            actual = actual.izquierda

        return actual.dato

    def maximo(self):
        if self.raiz is None:
            return None

        actual = self.raiz

        while actual.derecha is not None:
            actual = actual.derecha

        return actual.dato

    # ALTURA
    def altura(self):
        return self._altura(self.raiz)

    def _altura(self, actual):
        if actual is None:
            return -1

        izquierda = self._altura(actual.izquierda)
        derecha = self._altura(actual.derecha)

        return 1 + max(izquierda, derecha)

    def contar_nodos(self):
        return self._contar_nodos(self.raiz)

    def _contar_nodos(self, actual):
        if actual is None:
            return 0

        return (1
                + self._contar_nodos(actual.izquierda)
                + self._contar_nodos(actual.derecha))

    def contar_hojas(self):
        return self._contar_hojas(self.raiz)

    def _contar_hojas(self, actual):
        if actual is None:
            return 0

        if actual.izquierda is None and actual.derecha is None:
            return 1

        return (self._contar_hojas(actual.izquierda)
                + self._contar_hojas(actual.derecha))

    def preorden(self):
        return self._preorden(self.raiz)

    def _preorden(self, actual):
        if actual is None:
            return []

        return ([actual.dato]
                + self._preorden(actual.izquierda)
                + self._preorden(actual.derecha))

    def inorden(self):
        return self._inorden(self.raiz)

    def _inorden(self, actual):
        if actual is None:
            return []

        return (self._inorden(actual.izquierda)
                + [actual.dato]
                + self._inorden(actual.derecha))

    def postorden(self):
        return self._postorden(self.raiz)

    def _postorden(self, actual):
        if actual is None:
            return []

        return (self._postorden(actual.izquierda)
                + self._postorden(actual.derecha)
                + [actual.dato])

    def por_niveles(self):
        if self.raiz is None:
            return []

        cola = [self.raiz]
        resultado = []

        while cola:
            actual = cola.pop(0)
            resultado.append(actual.dato)

            if actual.izquierda is not None:
                cola.append(actual.izquierda)

            if actual.derecha is not None:
                cola.append(actual.derecha)

        return resultado