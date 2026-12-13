from estructuras.cola import Cola


class ColaPrioridad:
    """Cola de prioridad con DOS colas internas: urgentes y normales.

    Justificacion: encolar y desencolar son O(1). Una lista ordenada
    costaria O(n) por insercion. Dentro de cada cola se respeta el orden
    de llegada, y las urgentes siempre salen antes que las normales.
    """

    def __init__(self):
        self._urgentes = Cola()
        self._normales = Cola()

    # O(1)
    def encolar(self, dato, urgente=False):
        """Agrega un dato a la cola urgente o a la normal."""
        if urgente:
            self._urgentes.encolar(dato)
        else:
            self._normales.encolar(dato)

    # O(1): primero las urgentes, luego las normales.
    def desencolar(self):
        """Saca el siguiente dato a atender. None si no hay ninguno."""
        if not self._urgentes.esta_vacia():
            return self._urgentes.desencolar()
        return self._normales.desencolar()

    # O(1)
    def frente(self):
        """Retorna el siguiente dato a atender sin sacarlo."""
        if not self._urgentes.esta_vacia():
            return self._urgentes.frente()
        return self._normales.frente()

    # O(1)
    def esta_vacia(self):
        """Indica si no hay datos en ninguna de las dos colas."""
        return self._urgentes.esta_vacia() and self._normales.esta_vacia()

    # O(n)
    def eliminar(self, dato, urgente):
        """Elimina un dato de su cola. Retorna True si lo encontro."""
        if urgente:
            return self._urgentes.eliminar(dato)
        return self._normales.eliminar(dato)

    # O(1): lo pone de primero en su cola (para deshacer una asignacion).
    def devolver_al_frente(self, dato, urgente):
        """Devuelve un dato al frente de su cola."""
        if urgente:
            self._urgentes.encolar_al_frente(dato)
        else:
            self._normales.encolar_al_frente(dato)

    # O(n)
    def mostrar(self):
        """Imprime las dos colas."""
        print("PEDIDOS URGENTES:")
        self._urgentes.mostrar()
        print("PEDIDOS NORMALES:")
        self._normales.mostrar()

    # O(1)
    def __len__(self):
        return len(self._urgentes) + len(self._normales)