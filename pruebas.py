"""Casos de prueba de DomiRuta. Ejecutar con: python pruebas.py"""
from estructuras.arbol import ArbolBST
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.pila import Pila
from estructuras.tabla_hash import TablaHash
from modelo.pedido import EstadoPedido, Pedido
from servicios.directorio_clientes import DirectorioClientes
from servicios.gestor_pedidos import GestorPedidos
from util.recursion import (buscar_recursivo, contar_urgentes,
                            invertir_lista, sumar_valores)


def verificar(nombre, condicion):
    print(("PASA  " if condicion else "FALLA ") + nombre)
    return condicion


def texto_desde_nodo(nodo):
    """Convierte una cadena de nodos en texto, por ejemplo '4 3 2 1'."""
    texto = ""
    while nodo is not None:
        texto += str(nodo.dato) + " "
        nodo = nodo.siguiente
    return texto.strip()


# ---------- Casos del documento ----------

def prueba_1_eliminar_lista_vacia():
    lista = ListaEnlazada()
    return verificar("1. Eliminar de una lista vacia -> False sin error",
                     lista.eliminar(5) is False)


def prueba_2_invertir_recursivo():
    lista = ListaEnlazada()
    for n in (1, 2, 3, 4):
        lista.insertar_final(n)
    nueva_cabeza = invertir_lista(lista.obtener_cabeza())
    return verificar("2. Invertir recursivamente 1->2->3->4 da 4->3->2->1",
                     texto_desde_nodo(nueva_cabeza) == "4 3 2 1")


def prueba_3_crear_cancelar_deshacer():
    directorio = DirectorioClientes()
    directorio.registrar_cliente(1, "Ana", "300", "Centro")
    gestor = GestorPedidos(directorio)
    pedido = gestor.crear_pedido(1, "Pizza", 30000, "Fatima", False)
    gestor.cancelar_pedido(pedido.id)
    cancelado = pedido.estado == EstadoPedido.CANCELADO
    gestor.deshacer()
    return verificar("3. Crear, cancelar y deshacer -> EN_ESPERA",
                     cancelado and pedido.estado == EstadoPedido.EN_ESPERA)


def prueba_4_cola_prioridad():
    cola = ColaPrioridad()
    cola.encolar("A", False)
    cola.encolar("B", True)
    cola.encolar("C", False)
    cola.encolar("D", True)
    orden = ""
    while not cola.esta_vacia():
        orden += cola.desencolar()
    return verificar("4. Cola de prioridad -> B, D, A, C (salio " + orden + ")",
                     orden == "BDAC")


def prueba_5_colisiones():
    tabla = TablaHash()
    for codigo in (3, 14, 25):
        tabla.insertar(codigo, "cliente" + str(codigo))
    misma_posicion = (tabla.indice(3) == 3 and tabla.indice(14) == 3
                      and tabla.indice(25) == 3)
    encontrados = (tabla.buscar(3) == "cliente3" and tabla.buscar(14) == "cliente14"
                   and tabla.buscar(25) == "cliente25")
    return verificar("5. Hash: 3, 14 y 25 en la posicion 3 y se encuentran",
                     misma_posicion and encontrados)


def prueba_6_redimensionar():
    tabla = TablaHash()
    for i in range(1, 13):
        tabla.insertar(i, i * 10)
    todos = True
    for i in range(1, 13):
        if tabla.buscar(i) != i * 10:
            todos = False
    return verificar("6. Hash: 12 elementos -> redimensiona (capacidad "
                     + str(tabla.capacidad()) + ") y conserva todo",
                     tabla.capacidad() > 11 and len(tabla) == 12 and todos)


# ---------- Pruebas adicionales ----------

def prueba_lista_enlazada():
    lista = ListaEnlazada()
    lista.insertar_final(2)
    lista.insertar_inicio(1)
    lista.insertar_final(4)
    lista.insertar_en(2, 3)          # 1 2 3 4
    ok = str(lista) == "1 -> 2 -> 3 -> 4" and len(lista) == 4
    ok = ok and lista.buscar(3) == 2 and lista.buscar(9) == -1
    ok = ok and lista.obtener(0) == 1
    lista.eliminar(4)                # elimina el ultimo: la cola debe actualizarse
    lista.insertar_final(5)
    ok = ok and str(lista) == "1 -> 2 -> 3 -> 5"
    try:
        lista.obtener(10)
        ok = False
    except IndexError:
        pass
    try:
        lista.insertar_en(10, 0)
        ok = False
    except IndexError:
        pass
    return verificar("Extra. ListaEnlazada: inserciones, buscar, obtener, eliminar", ok)


def prueba_pila():
    pila = Pila()
    pila.apilar(1)
    pila.apilar(2)
    ok = pila.cima() == 2 and len(pila) == 2 and pila.desapilar() == 2
    pila.desapilar()
    try:
        pila.desapilar()
        ok = False
    except IndexError:
        pass
    return verificar("Extra. Pila: LIFO y IndexError si esta vacia", ok and pila.esta_vacia())


def prueba_recursion():
    lista = ListaEnlazada()
    lista.insertar_final(Pedido(1, 1, "a", 100.0, "X", True))
    lista.insertar_final(Pedido(2, 1, "b", 50.0, "X", False))
    lista.insertar_final(Pedido(3, 1, "c", 25.0, "X", True))
    ok = sumar_valores(lista.obtener_cabeza()) == 175.0
    ok = ok and contar_urgentes(lista.obtener_cabeza()) == 2
    ok = ok and buscar_recursivo(lista.obtener_cabeza(), lista.obtener(1))
    ok = ok and not buscar_recursivo(lista.obtener_cabeza(), "no existe")
    ok = ok and sumar_valores(None) == 0
    return verificar("Extra. Recursion: sumar, contar urgentes y buscar", ok)


def prueba_bst():
    arbol = ArbolBST()
    for n in (50, 30, 70, 20, 40, 60, 80):
        arbol.insertar(n)
    ok = str(arbol.preorden()) == "50 -> 30 -> 20 -> 40 -> 70 -> 60 -> 80"
    ok = ok and str(arbol.inorden()) == "20 -> 30 -> 40 -> 50 -> 60 -> 70 -> 80"
    ok = ok and str(arbol.postorden()) == "20 -> 40 -> 30 -> 60 -> 80 -> 70 -> 50"
    ok = ok and str(arbol.por_niveles()) == "50 -> 30 -> 70 -> 20 -> 40 -> 60 -> 80"
    ok = ok and arbol.altura() == 2 and arbol.contar_nodos() == 7
    ok = ok and arbol.contar_hojas() == 4
    ok = ok and arbol.minimo() == 20 and arbol.maximo() == 80
    ok = ok and arbol.insertar(50) is False        # no admite repetidos
    arbol.eliminar(20)                              # hoja
    ok = ok and str(arbol.inorden()) == "30 -> 40 -> 50 -> 60 -> 70 -> 80"
    arbol.eliminar(30)                              # un hijo
    ok = ok and str(arbol.inorden()) == "40 -> 50 -> 60 -> 70 -> 80"
    arbol.eliminar(50)                              # dos hijos (la raiz)
    ok = ok and str(arbol.inorden()) == "40 -> 60 -> 70 -> 80"
    ok = ok and arbol.eliminar(999) is False
    return verificar("Extra. BST: recorridos, altura, hojas y 3 casos de eliminacion", ok)


def prueba_deshacer_asignacion():
    directorio = DirectorioClientes()
    directorio.registrar_cliente(1, "Ana", "300", "Centro")
    gestor = GestorPedidos(directorio)
    normal = gestor.crear_pedido(1, "Hamburguesa", 15000, "Palermo", False)
    urgente = gestor.crear_pedido(1, "Medicina", 20000, "Milan", True)
    asignado = gestor.asignar_siguiente()        # debe salir el urgente
    ok1 = asignado is urgente and urgente.estado == EstadoPedido.ASIGNADO
    gestor.deshacer()                            # el urgente vuelve al frente
    ok2 = urgente.estado == EstadoPedido.EN_ESPERA
    ok3 = gestor.asignar_siguiente() is urgente
    return verificar("Extra. Asignar urgente primero y deshacer la asignacion",
                     ok1 and ok2 and ok3 and normal.estado == EstadoPedido.EN_ESPERA)


def prueba_deshacer_crear():
    directorio = DirectorioClientes()
    cliente = directorio.registrar_cliente(1, "Ana", "300", "Centro")
    gestor = GestorPedidos(directorio)
    pedido = gestor.crear_pedido(1, "Pizza", 30000, "Fatima", False)
    ok = len(cliente.historial) == 1 and cliente.total_historial() == 30000
    gestor.deshacer()
    ok = ok and len(cliente.historial) == 0 and gestor.buscar_pedido(pedido.id) is None
    ok = ok and gestor.asignar_siguiente() is None and gestor.deshacer() is None
    return verificar("Extra. Deshacer 'crear pedido' lo quita de todo; pila vacia da None", ok)


def prueba_directorio():
    directorio = DirectorioClientes()
    for codigo in (50, 30, 70, 20, 40, 60, 80):
        directorio.registrar_cliente(codigo, "C" + str(codigo), "300", "Centro")
    repetido = directorio.registrar_cliente(50, "Otro", "1", "X") is None
    ordenados = texto_desde_nodo(directorio.clientes_ordenados().obtener_cabeza())
    rango = texto_desde_nodo(directorio.clientes_en_rango(35, 65).obtener_cabeza())
    ok = repetido and directorio.buscar_cliente(40).nombre == "C40"
    ok = ok and directorio.buscar_cliente(99) is None
    ok = ok and ordenados.count("Cliente") == 7
    ok = ok and rango.count("Cliente") == 3 and "Cliente 40" in rango
    ok = ok and "Cliente 60" in rango and "Cliente 30" not in rango
    return verificar("Extra. Directorio: hash + BST, ordenados y rango [35, 65]", ok)


def ejecutar_pruebas():
    """Ejecuta todas las pruebas e imprime cuantas pasaron."""
    print("\n===== PRUEBAS DE DOMIRUTA =====")
    resultados = [
        prueba_1_eliminar_lista_vacia(),
        prueba_2_invertir_recursivo(),
        prueba_3_crear_cancelar_deshacer(),
        prueba_4_cola_prioridad(),
        prueba_5_colisiones(),
        prueba_6_redimensionar(),
        prueba_lista_enlazada(),
        prueba_pila(),
        prueba_recursion(),
        prueba_bst(),
        prueba_deshacer_asignacion(),
        prueba_deshacer_crear(),
        prueba_directorio(),
    ]
    pasaron = 0
    for r in resultados:
        if r:
            pasaron += 1
    print("Resultado:", pasaron, "de", len(resultados), "pruebas pasaron")


if __name__ == "__main__":
    ejecutar_pruebas()