def sumar_valores(nodo):
    """Suma el valor de todos los pedidos de una lista."""
    # Caso base: no hay mas nodos.
    if nodo is None:
        return 0
    # Caso recursivo: valor de este pedido + suma del resto.
    return nodo.dato.valor + sumar_valores(nodo.siguiente)


# O(n). Recursion LINEAL.
def contar_urgentes(nodo):
    """Cuenta los pedidos urgentes de una lista."""
    # Caso base: no hay mas nodos.
    if nodo is None:
        return 0
    # Caso recursivo: 1 si este es urgente (0 si no) + los urgentes del resto.
    if nodo.dato.urgente:
        return 1 + contar_urgentes(nodo.siguiente)
    return contar_urgentes(nodo.siguiente)


# O(n). Recursion DE COLA (la llamada recursiva es lo ultimo que se hace).
def buscar_recursivo(nodo, dato):
    """Indica si un dato esta en la lista."""
    # Caso base 1: se acabo la lista y no se encontro.
    if nodo is None:
        return False
    # Caso base 2: se encontro.
    if nodo.dato == dato:
        return True
    # Caso recursivo: buscar en el resto.
    return buscar_recursivo(nodo.siguiente, dato)


# O(n). Recursion LINEAL.
def invertir_lista(nodo):
    """Invierte la lista cambiando los enlaces. Retorna la nueva cabeza."""
    # Caso base: lista vacia o un solo nodo (ya esta invertida).
    if nodo is None or nodo.siguiente is None:
        return nodo
    # Caso recursivo: invertir el resto y poner este nodo al final.
    nueva_cabeza = invertir_lista(nodo.siguiente)
    nodo.siguiente.siguiente = nodo
    nodo.siguiente = None
    return nueva_cabeza
