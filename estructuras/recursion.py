def sumar_valores(valores):
    if len(valores) == 0:
        return 0

    return valores[0] + sumar_valores(valores[1:])

def contar_urgentes(pedidos):
    if len(pedidos) == 0:
        return 0

    if pedidos[0].urgente:
        return 1 + contar_urgentes(pedidos[1:])

    return contar_urgentes(pedidos[1:])

def buscar_recursivo(lista, dato, posicion=0):
    if posicion >= len(lista):
        return -1

    if lista[posicion] == dato:
        return posicion

    return buscar_recursivo(lista, dato, posicion + 1)

def invertir_lista(lista):
    if len(lista) <= 1:
        return lista

    return invertir_lista(lista[1:]) + [lista[0]]