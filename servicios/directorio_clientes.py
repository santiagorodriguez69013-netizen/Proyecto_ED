from estructuras.arbol import ArbolBST
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente


class DirectorioClientes:
    """Guarda los clientes en dos estructuras que se complementan:

    - TablaHash: buscar un cliente por codigo, O(1) promedio.
    - ArbolBST: tener los clientes ordenados para los reportes.
    """

    def __init__(self):
        self._tabla = TablaHash()
        self._arbol = ArbolBST()

    # O(h) por el arbol (h = altura; O(n) si el BST queda degenerado).
    def registrar_cliente(self, codigo, nombre, telefono, barrio):
        """Registra un cliente. Retorna None si el codigo ya existe."""
        if self._tabla.buscar(codigo) is not None:
            return None
        cliente = Cliente(codigo, nombre, telefono, barrio)
        self._tabla.insertar(codigo, cliente)
        self._arbol.insertar(cliente)
        return cliente

    # O(1) promedio: usa la tabla hash.
    def buscar_cliente(self, codigo):
        """Retorna el cliente con ese codigo, o None si no existe."""
        return self._tabla.buscar(codigo)

    # O(n): recorrido inorden del BST.
    def clientes_ordenados(self):
        """Retorna una lista con todos los clientes ordenados por codigo."""
        return self._arbol.inorden()

    # O(h + k): solo baja por las ramas que pueden tener codigos en [a, b].
    def clientes_en_rango(self, a, b):
        """Retorna los clientes con codigo entre a y b (incluidos), ordenados."""
        resultado = ListaEnlazada()
        self._recoger_rango(self._arbol.obtener_raiz(), a, b, resultado)
        return resultado

    # O(1)
    def __len__(self):
        return len(self._tabla)

    def _recoger_rango(self, nodo, a, b, resultado):
        # Caso base: nodo vacio.
        if nodo is None:
            return
        codigo = nodo.dato.codigo
        # Poda: a la izquierda solo hay codigos menores; si codigo <= a, no vale la pena ir.
        if codigo > a:
            self._recoger_rango(nodo.izquierda, a, b, resultado)
        # Recorrido inorden: el nodo va en medio.
        if codigo >= a and codigo <= b:
            resultado.insertar_final(nodo.dato)
        # Poda: a la derecha solo hay codigos mayores; si codigo >= b, no vale la pena ir.
        if codigo < b:
            self._recoger_rango(nodo.derecha, a, b, resultado)