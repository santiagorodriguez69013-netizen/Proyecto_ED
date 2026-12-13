from estructuras.lista_enlazada import ListaEnlazada
from util.recursion import contar_urgentes, sumar_valores


class Cliente:
    """Un cliente de DomiRuta. Se compara por su codigo."""

    def __init__(self, codigo, nombre, telefono, barrio):
        self.codigo = codigo
        self.nombre = nombre
        self.telefono = telefono
        self.barrio = barrio
        self.historial = ListaEnlazada()  # pedidos del cliente

    # O(1): inserta al inicio, asi el pedido mas reciente queda primero.
    def agregar_pedido(self, pedido):
        """Agrega un pedido al historial del cliente."""
        self.historial.insertar_inicio(pedido)

    # O(n): recursivo.
    def total_historial(self):
        """Suma (recursiva) del valor de todos sus pedidos."""
        return sumar_valores(self.historial.obtener_cabeza())

    # O(n): recursivo.
    def urgentes_historial(self):
        """Cantidad (recursiva) de pedidos urgentes del historial."""
        return contar_urgentes(self.historial.obtener_cabeza())

    # O(n)
    def mostrar_historial(self):
        """Imprime el historial, del pedido mas reciente al mas antiguo."""
        if self.historial.esta_vacia():
            print("  (sin pedidos)")
        else:
            self.historial.mostrar()

    # Comparaciones por codigo: el arbol BST las necesita (<, > y ==).
    def __lt__(self, otro):
        return self.codigo < otro.codigo

    def __gt__(self, otro):
        return self.codigo > otro.codigo

    def __eq__(self, otro):
        return self.codigo == otro.codigo

    def __str__(self):
        return ("Cliente " + str(self.codigo) + " | " + self.nombre
                + " | " + self.telefono + " | " + self.barrio)