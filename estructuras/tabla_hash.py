from estructuras.lista_enlazada import ListaEnlazada


class Entrada:
    """Pareja clave-valor que se guarda en cada nodo de la tabla."""

    def __init__(self, clave, valor):
        self.clave = clave
        self.valor = valor

    def __eq__(self, otro):
        # Dos entradas son iguales si tienen la misma clave.
        # Asi ListaEnlazada.eliminar() sirve para borrar por clave.
        return self.clave == otro.clave


class TablaHash:
    """Tabla hash con llave entera. Las colisiones se resuelven por encadenamiento."""

    def __init__(self):
        self._capacidad = 11                    # numero primo
        self._tabla = [None] * self._capacidad  # arreglo fijo: solo acceso por indice
        self._cantidad = 0

    # O(1)
    def indice(self, clave):
        """Posicion del arreglo que le corresponde a la clave (funcion hash)."""
        return clave % self._capacidad

    # O(1) promedio; O(n) si hay que redimensionar.
    def insertar(self, clave, valor):
        """Guarda un valor con su clave. Si la clave ya existe, cambia el valor."""
        existente = self._buscar_entrada(clave)
        if existente is not None:
            existente.valor = valor
            return

        posicion = self.indice(clave)
        if self._tabla[posicion] is None:
            self._tabla[posicion] = ListaEnlazada()
        self._tabla[posicion].insertar_inicio(Entrada(clave, valor))
        self._cantidad += 1

        if self.factor_carga() > 0.75:
            self._redimensionar()

    # O(1) promedio; O(n) en el peor caso (todo en una misma posicion).
    def buscar(self, clave):
        """Retorna el valor de la clave, o None si no existe."""
        entrada = self._buscar_entrada(clave)
        if entrada is None:
            return None
        return entrada.valor

    # O(1) promedio; O(n) en el peor caso.
    def eliminar(self, clave):
        """Elimina la clave. Retorna True si existia."""
        lista = self._tabla[self.indice(clave)]
        if lista is None:
            return False
        eliminado = lista.eliminar(Entrada(clave, None))
        if eliminado:
            self._cantidad -= 1
        return eliminado

    # O(1)
    def factor_carga(self):
        """Elementos guardados dividido entre la capacidad."""
        return self._cantidad / self._capacidad

    # O(1)
    def capacidad(self):
        """Tamano actual del arreglo."""
        return self._capacidad

    # O(1)
    def __len__(self):
        return self._cantidad

    # ---------- metodos internos ----------

    def _buscar_entrada(self, clave):
        lista = self._tabla[self.indice(clave)]
        if lista is None:
            return None
        actual = lista.obtener_cabeza()
        while actual is not None:
            if actual.dato.clave == clave:
                return actual.dato
            actual = actual.siguiente
        return None

    # O(n + capacidad): reubica todos los elementos en el arreglo nuevo.
    def _redimensionar(self):
        vieja_tabla = self._tabla
        vieja_capacidad = self._capacidad

        self._capacidad = self._siguiente_primo(vieja_capacidad * 2)
        self._tabla = [None] * self._capacidad

        for i in range(vieja_capacidad):
            if vieja_tabla[i] is None:
                continue
            actual = vieja_tabla[i].obtener_cabeza()
            while actual is not None:
                entrada = actual.dato
                posicion = self.indice(entrada.clave)
                if self._tabla[posicion] is None:
                    self._tabla[posicion] = ListaEnlazada()
                self._tabla[posicion].insertar_inicio(entrada)
                actual = actual.siguiente

    def _es_primo(self, n):
        if n < 2:
            return False
        divisor = 2
        while divisor * divisor <= n:
            if n % divisor == 0:
                return False
            divisor += 1
        return True

    def _siguiente_primo(self, n):
        while not self._es_primo(n):
            n += 1
        return n