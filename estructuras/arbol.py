from estructuras.cola import Cola
from estructuras.lista_enlazada import ListaEnlazada


class NodoArbol:
    """Nodo de un arbol binario: un dato y dos hijos."""

    def __init__(self, dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None


class ArbolBST:
    """Arbol binario de busqueda. Los datos deben poder compararse con < y >."""

    def __init__(self):
        self._raiz = None


    def obtener_raiz(self):
        """Retorna el nodo raiz (None si el arbol esta vacio)."""
        return self._raiz

    
    def insertar(self, dato):
        """Inserta un dato. Retorna False si ya existia (no se repiten)."""
        nuevo = NodoArbol(dato)
        if self._raiz is None:
            self._raiz = nuevo
            return True
        actual = self._raiz
        while True:
            if dato < actual.dato:
                if actual.izquierda is None:
                    actual.izquierda = nuevo
                    return True
                actual = actual.izquierda
            elif dato > actual.dato:
                if actual.derecha is None:
                    actual.derecha = nuevo
                    return True
                actual = actual.derecha
            else:
                return False

    # O(h)
    def buscar(self, dato):
        """Indica si el dato esta en el arbol."""
        actual = self._raiz
        while actual is not None:
            if dato == actual.dato:
                return True
            if dato < actual.dato:
                actual = actual.izquierda
            else:
                actual = actual.derecha
        return False

    # O(h)
    def eliminar(self, dato):
        """Elimina un dato (hoja, un hijo o dos hijos). False si no existia."""
        if not self.buscar(dato):
            return False
        self._raiz = self._eliminar(self._raiz, dato)
        return True

    def _eliminar(self, actual, dato):
        if actual is None:
            return None
        if dato < actual.dato:
            actual.izquierda = self._eliminar(actual.izquierda, dato)
        elif dato > actual.dato:
            actual.derecha = self._eliminar(actual.derecha, dato)
        else:
            # Caso 1: hoja.
            if actual.izquierda is None and actual.derecha is None:
                return None
            # Caso 2: un solo hijo.
            if actual.izquierda is None:
                return actual.derecha
            if actual.derecha is None:
                return actual.izquierda
            # Caso 3: dos hijos. Se reemplaza por el sucesor inorden
            # (el menor del subarbol derecho) y se borra ese sucesor.
            sucesor = actual.derecha
            while sucesor.izquierda is not None:
                sucesor = sucesor.izquierda
            actual.dato = sucesor.dato
            actual.derecha = self._eliminar(actual.derecha, sucesor.dato)
        return actual

    # O(h)
    def minimo(self):
        """Retorna el menor dato (None si esta vacio)."""
        if self._raiz is None:
            return None
        actual = self._raiz
        while actual.izquierda is not None:
            actual = actual.izquierda
        return actual.dato

    # O(h)
    def maximo(self):
        """Retorna el mayor dato (None si esta vacio)."""
        if self._raiz is None:
            return None
        actual = self._raiz
        while actual.derecha is not None:
            actual = actual.derecha
        return actual.dato

    # O(n)
    def altura(self):
        """Altura del arbol (-1 si esta vacio, 0 si solo tiene la raiz)."""
        return self._altura(self._raiz)

    def _altura(self, actual):
        if actual is None:                      # caso base
            return -1
        izq = self._altura(actual.izquierda)    # caso recursivo
        der = self._altura(actual.derecha)
        if izq > der:
            return 1 + izq
        return 1 + der

    # O(n)
    def contar_nodos(self):
        """Cantidad de nodos del arbol."""
        return self._contar_nodos(self._raiz)

    def _contar_nodos(self, actual):
        if actual is None:
            return 0
        return 1 + self._contar_nodos(actual.izquierda) + self._contar_nodos(actual.derecha)

    # O(n)
    def contar_hojas(self):
        """Cantidad de hojas (nodos sin hijos)."""
        return self._contar_hojas(self._raiz)

    def _contar_hojas(self, actual):
        if actual is None:
            return 0
        if actual.izquierda is None and actual.derecha is None:
            return 1
        return self._contar_hojas(actual.izquierda) + self._contar_hojas(actual.derecha)

    # O(n): raiz, izquierda, derecha.
    def preorden(self):
        """Recorrido preorden. Retorna una ListaEnlazada."""
        resultado = ListaEnlazada()
        self._preorden(self._raiz, resultado)
        return resultado

    def _preorden(self, actual, resultado):
        if actual is None:
            return
        resultado.insertar_final(actual.dato)
        self._preorden(actual.izquierda, resultado)
        self._preorden(actual.derecha, resultado)

    # O(n): izquierda, raiz, derecha (queda ordenado).
    def inorden(self):
        """Recorrido inorden. Retorna una ListaEnlazada ordenada."""
        resultado = ListaEnlazada()
        self._inorden(self._raiz, resultado)
        return resultado

    def _inorden(self, actual, resultado):
        if actual is None:
            return
        self._inorden(actual.izquierda, resultado)
        resultado.insertar_final(actual.dato)
        self._inorden(actual.derecha, resultado)

    # O(n): izquierda, derecha, raiz.
    def postorden(self):
        """Recorrido postorden. Retorna una ListaEnlazada."""
        resultado = ListaEnlazada()
        self._postorden(self._raiz, resultado)
        return resultado

    def _postorden(self, actual, resultado):
        if actual is None:
            return
        self._postorden(actual.izquierda, resultado)
        self._postorden(actual.derecha, resultado)
        resultado.insertar_final(actual.dato)

    # O(n): usa una Cola para ir nivel por nivel.
    def por_niveles(self):
        """Recorrido por niveles (anchura). Retorna una ListaEnlazada."""
        resultado = ListaEnlazada()
        if self._raiz is None:
            return resultado
        cola = Cola()
        cola.encolar(self._raiz)
        while not cola.esta_vacia():
            actual = cola.desencolar()
            resultado.insertar_final(actual.dato)
            if actual.izquierda is not None:
                cola.encolar(actual.izquierda)
            if actual.derecha is not None:
                cola.encolar(actual.derecha)
        return resultado