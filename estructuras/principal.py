from pedido import Pedido, EstadoPedido
from colas import Colas, ColaPrioridad
from pila import Pila
from operacion import Operacion
from lista_enlazada import ListaEnlazada
from arbol_bst import ArbolBST

pedidos = ColaPrioridad()
historial = Pila()
lista_pedidos = ListaEnlazada()
directorio_clientes = ArbolBST()

def registrar_pedido():
    print("\n--- REGISTRAR PEDIDO ---")

    id = int(input("Ingrese el ID del pedido: "))
    codigo = int(input("Ingrese el codigo del cliente: "))
    descripcion = input("Descripcion del pedido: ")
    valor = float(input("Valor del pedido: "))
    barrio = input("Barrio de destino: ")

    urgente = input("¿Es urgente? (s/n): ").lower()

    nuevo = Pedido(
        id, codigo, descripcion, valor, barrio,
        urgente == "s"
    )

    pedidos.encolar(nuevo, nuevo.urgente)
    lista_pedidos.insertar_final(nuevo)

    directorio_clientes.insertar(codigo)

    print("Pedido registrado correctamente")

def mostrar_pedidos():
    print("\n--- LISTA DE PEDIDOS ---")
    lista_pedidos.mostrar()

def atender_pedido():
    print("\n--- ATENDER PEDIDO ---")

    pedido = pedidos.desencolar()

    if pedido is None:
        print("No hay pedidos pendientes")
        return

    estado_anterior = pedido.estado

    pedido.cambiar_estado(EstadoPedido.Asignado)

    operacion = Operacion(
        "Cambio de estado",
        pedido,
        estado_anterior
    )

    historial.apilar(operacion)

    print("Pedido asignado correctamente")
    pedido.mostrar()

def deshacer_operacion():
    print("\n--- DESHACER OPERACION ---")

    operacion = historial.desapilar()

    if operacion is None:
        print("No hay operaciones para deshacer")
        return

    if operacion.tipo == "Cambio de estado":
        operacion.dato.cambiar_estado(
            operacion.estado_anterior
        )

        print("Se recupero el estado anterior del pedido")
    else:
        print("Tipo de operacion no reconocido")

def buscar_cliente():
    print("\n--- BUSCAR CLIENTE ---")

    codigo = int(input("Ingrese el codigo del cliente: "))

    if directorio_clientes.buscar(codigo):
        print("El cliente se encuentra registrado")
    else:
        print("El cliente no se encuentra registrado")

def mostrar_arbol():
    print("\n--- DIRECTORIO DE CLIENTES ---")

    print("Clientes:", directorio_clientes.inorden())
    print("Cantidad:", directorio_clientes.contar_nodos())
    print("Altura:", directorio_clientes.altura())

def menu():
    while True:
        print("\n========== SISTEMA DE PEDIDOS ==========")
        print("1. Registrar pedido")
        print("2. Mostrar pedidos")
        print("3. Atender pedido")
        print("4. Deshacer ultima operacion")
        print("5. Buscar cliente")
        print("6. Mostrar directorio de clientes")
        print("7. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            registrar_pedido()

        elif opcion == "2":
            mostrar_pedidos()

        elif opcion == "3":
            atender_pedido()

        elif opcion == "4":
            deshacer_operacion()

        elif opcion == "5":
            buscar_cliente()

        elif opcion == "6":
            mostrar_arbol()

        elif opcion == "7":
            print("Gracias por utilizar el sistema")
            break

        else:
            print("Opcion incorrecta")

if __name__ == "__main__":
    menu()