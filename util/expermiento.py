"""Experimento: busqueda de clientes en ListaEnlazada vs TablaHash.

Carga 10 000 clientes y mide el tiempo de 1 000 busquedas en cada estructura.
Ejecutar con: python experimento.py
"""
import random
import time

from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente

TOTAL_CLIENTES = 10000
TOTAL_BUSQUEDAS = 1000


def codigo_de(i):
    """Codigo unico y de apariencia aleatoria para el cliente numero i."""
    return (i * 7919) % 1000003 + 1


def ejecutar_experimento():
    """Mide y muestra el tiempo de las busquedas."""
    print("\n===== EXPERIMENTO: LISTA ENLAZADA vs TABLA HASH =====")
    print("Cargando", TOTAL_CLIENTES, "clientes...")

    lista = ListaEnlazada()
    tabla = TablaHash()
    for i in range(1, TOTAL_CLIENTES + 1):
        cliente = Cliente(codigo_de(i), "Cliente " + str(i), "300", "Centro")
        lista.insertar_final(cliente)
        tabla.insertar(cliente.codigo, cliente)

    random.seed(42)  # semilla fija: siempre se buscan los mismos clientes
    objetivos = ListaEnlazada()
    for _ in range(TOTAL_BUSQUEDAS):
        objetivos.insertar_final(codigo_de(random.randint(1, TOTAL_CLIENTES)))

    # --- Busqueda lineal en la lista ---
    inicio = time.perf_counter()
    encontrados_lista = 0
    actual = objetivos.obtener_cabeza()
    while actual is not None:
        posicion = lista.buscar(Cliente(actual.dato, "", "", ""))
        if posicion != -1:
            encontrados_lista += 1
        actual = actual.siguiente
    tiempo_lista = time.perf_counter() - inicio

    # --- Busqueda en la tabla hash ---
    inicio = time.perf_counter()
    encontrados_hash = 0
    actual = objetivos.obtener_cabeza()
    while actual is not None:
        if tabla.buscar(actual.dato) is not None:
            encontrados_hash += 1
        actual = actual.siguiente
    tiempo_hash = time.perf_counter() - inicio

    print("")
    print("Estructura        | Busquedas | Encontrados | Tiempo (s)")
    print("------------------+-----------+-------------+-----------")
    print("ListaEnlazada     |", TOTAL_BUSQUEDAS, "     |", encontrados_lista,
          "      |", round(tiempo_lista, 4))
    print("TablaHash         |", TOTAL_BUSQUEDAS, "     |", encontrados_hash,
          "      |", round(tiempo_hash, 6))
    if tiempo_hash > 0:
        print("La tabla hash fue", round(tiempo_lista / tiempo_hash), "veces mas rapida.")
    print("Capacidad final de la tabla:", tabla.capacidad(),
          "| factor de carga:", round(tabla.factor_carga(), 3))


if __name__ == "__main__":
    ejecutar_experimento()