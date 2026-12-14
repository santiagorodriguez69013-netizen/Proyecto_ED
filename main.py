"""Menu principal de DomiRuta. Ejecutar con: python main.py"""
from expermiento import ejecutar_experimento
from pruebas import ejecutar_pruebas
from servicios.directorio_clientes import DirectorioClientes
from servicios.gestor_pedidos import GestorPedidos

directorio = DirectorioClientes()
gestor = GestorPedidos(directorio)


def leer_entero(mensaje):
    """Pide un entero y repite hasta que el usuario escriba uno valido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe escribir un numero entero.")


def leer_decimal(mensaje):
    """Pide un numero decimal y repite hasta que sea valido."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Debe escribir un numero.")


def imprimir_clientes(lista):
    """Imprime una lista de clientes o avisa si esta vacia."""
    if lista.esta_vacia():
        print("  (no hay clientes)")
    else:
        lista.mostrar()


def registrar_cliente():
    print("\n--- REGISTRAR CLIENTE ---")
    codigo = leer_entero("Codigo: ")
    nombre = input("Nombre: ")
    telefono = input("Telefono: ")
    barrio = input("Barrio: ")
    if directorio.registrar_cliente(codigo, nombre, telefono, barrio) is None:
        print("Ya existe un cliente con ese codigo.")
    else:
        print("Cliente registrado.")


def buscar_cliente():
    print("\n--- BUSCAR CLIENTE ---")
    cliente = directorio.buscar_cliente(leer_entero("Codigo: "))
    print(cliente if cliente is not None else "El cliente no existe.")


def crear_pedido():
    print("\n--- CREAR PEDIDO ---")
    codigo = leer_entero("Codigo del cliente: ")
    descripcion = input("Descripcion: ")
    valor = leer_decimal("Valor: ")
    barrio = input("Barrio de destino: ")
    urgente = input("Es urgente? (s/n): ").lower() == "s"
    pedido = gestor.crear_pedido(codigo, descripcion, valor, barrio, urgente)
    if pedido is None:
        print("El cliente no existe. Registrelo primero.")
    else:
        print("Pedido creado:", pedido)


def asignar_siguiente():
    print("\n--- ASIGNAR SIGUIENTE PEDIDO ---")
    pedido = gestor.asignar_siguiente()
    print(pedido if pedido is not None else "No hay pedidos en espera.")


def cancelar_pedido():
    print("\n--- CANCELAR PEDIDO ---")
    if gestor.cancelar_pedido(leer_entero("ID del pedido: ")):
        print("Pedido cancelado.")
    else:
        print("No existe o ya no esta en espera.")


def ver_cola():
    print("\n--- COLA DE ESPERA ---")
    gestor.ver_cola_espera()


def deshacer():
    print("\n--- DESHACER ---")
    operacion = gestor.deshacer()
    if operacion is None:
        print("No hay operaciones para deshacer.")
    else:
        print("Se deshizo:", operacion.tipo)


def clientes_ordenados():
    print("\n--- CLIENTES ORDENADOS (inorden) ---")
    imprimir_clientes(directorio.clientes_ordenados())


def clientes_en_rango():
    print("\n--- CLIENTES EN UN RANGO ---")
    a = leer_entero("Codigo minimo: ")
    b = leer_entero("Codigo maximo: ")
    imprimir_clientes(directorio.clientes_en_rango(a, b))


def ver_historial():
    print("\n--- HISTORIAL DE UN CLIENTE ---")
    cliente = directorio.buscar_cliente(leer_entero("Codigo: "))
    if cliente is None:
        print("El cliente no existe.")
        return
    print(cliente)
    cliente.mostrar_historial()
    print("Total de sus pedidos (recursivo): $", cliente.total_historial())
    print("Pedidos urgentes (recursivo):", cliente.urgentes_historial())


def menu():
    while True:
        print("\n========== DOMIRUTA MANIZALES ==========")
        print("1. Registrar cliente")
        print("2. Buscar cliente por codigo")
        print("3. Crear pedido")
        print("4. Asignar siguiente pedido")
        print("5. Cancelar pedido")
        print("6. Ver cola de espera")
        print("7. Deshacer ultima operacion")
        print("8. Reporte: clientes ordenados")
        print("9. Reporte: clientes en un rango de codigos")
        print("10. Historial de un cliente")
        print("11. Ejecutar pruebas")
        print("12. Experimento lista vs tabla hash")
        print("0. Salir")
        opcion = input("Opcion: ")

        if opcion == "1":
            registrar_cliente()
        elif opcion == "2":
            buscar_cliente()
        elif opcion == "3":
            crear_pedido()
        elif opcion == "4":
            asignar_siguiente()
        elif opcion == "5":
            cancelar_pedido()
        elif opcion == "6":
            ver_cola()
        elif opcion == "7":
            deshacer()
        elif opcion == "8":
            clientes_ordenados()
        elif opcion == "9":
            clientes_en_rango()
        elif opcion == "10":
            ver_historial()
        elif opcion == "11":
            ejecutar_pruebas()
        elif opcion == "12":
            ejecutar_experimento()
        elif opcion == "0":
            print("Hasta luego.")
            break
        else:
            print("Opcion incorrecta.")


if __name__ == "__main__":
    menu()