from estructuras.cola_prioridad import ColaPrioridad
from estructuras.pila import Pila
from estructuras.tabla_hash import TablaHash
from modelo.operacion import Operacion
from modelo.pedido import EstadoPedido, Pedido

# Tipos de operacion que se guardan en la pila de deshacer.
CREAR = "Crear pedido"
CANCELAR = "Cancelar pedido"
CAMBIAR_ESTADO = "Cambiar estado"


class GestorPedidos:
    """Maneja el flujo de pedidos: crear, asignar, cancelar y deshacer."""

    def __init__(self, directorio):
        self._directorio = directorio
        self._pedidos = TablaHash()          # busqueda de pedidos por id
        self._cola = ColaPrioridad()         # pedidos en espera
        self._historial = Pila()             # operaciones para deshacer
        self._proximo_id = 1

    # O(1) promedio.
    def crear_pedido(self, codigo_cliente, descripcion, valor, barrio_destino, urgente):
        """Crea un pedido y lo manda a la cola. None si el cliente no existe."""
        cliente = self._directorio.buscar_cliente(codigo_cliente)
        if cliente is None:
            return None

        pedido = Pedido(self._proximo_id, codigo_cliente, descripcion,
                        valor, barrio_destino, urgente)
        self._proximo_id += 1

        self._pedidos.insertar(pedido.id, pedido)
        self._cola.encolar(pedido, urgente)
        cliente.agregar_pedido(pedido)
        self._historial.apilar(Operacion(CREAR, pedido, None))
        return pedido

    # O(1): desencolar de la cola de prioridad.
    def asignar_siguiente(self):
        """Asigna el siguiente pedido (urgentes primero). None si no hay."""
        pedido = self._cola.desencolar()
        if pedido is None:
            return None

        estado_anterior = pedido.estado
        pedido.cambiar_estado(EstadoPedido.ASIGNADO)
        self._historial.apilar(Operacion(CAMBIAR_ESTADO, pedido, estado_anterior))
        return pedido

    # O(n): sacar el pedido de la cola puede recorrerla.
    def cancelar_pedido(self, id_pedido):
        """Cancela un pedido que este EN_ESPERA. Retorna False si no se puede."""
        pedido = self._pedidos.buscar(id_pedido)
        if pedido is None or pedido.estado != EstadoPedido.EN_ESPERA:
            return False

        self._cola.eliminar(pedido, pedido.urgente)
        estado_anterior = pedido.estado
        pedido.cambiar_estado(EstadoPedido.CANCELADO)
        self._historial.apilar(Operacion(CANCELAR, pedido, estado_anterior))
        return True

    # O(1) promedio.
    def buscar_pedido(self, id_pedido):
        """Retorna el pedido con ese id, o None."""
        return self._pedidos.buscar(id_pedido)

    # O(n)
    def ver_cola_espera(self):
        """Imprime los pedidos en espera."""
        self._cola.mostrar()

    # O(1) normalmente; O(n) si hay que sacar un pedido de la cola.
    def deshacer(self):
        """Revierte la ultima operacion. Retorna la operacion o None si no hay."""
        if self._historial.esta_vacia():
            return None
        operacion = self._historial.desapilar()
        pedido = operacion.dato_afectado

        if operacion.tipo == CREAR:
            # Quitar el pedido de todos los lugares donde se guardo.
            self._cola.eliminar(pedido, pedido.urgente)
            self._pedidos.eliminar(pedido.id)
            cliente = self._directorio.buscar_cliente(pedido.codigo_cliente)
            if cliente is not None:
                cliente.historial.eliminar(pedido)

        elif operacion.tipo == CANCELAR:
            # Vuelve a EN_ESPERA y regresa a la cola (al final de su cola).
            pedido.cambiar_estado(operacion.estado_anterior)
            self._cola.encolar(pedido, pedido.urgente)

        elif operacion.tipo == CAMBIAR_ESTADO:
            # Vuelve a EN_ESPERA y regresa al frente: era el siguiente en salir.
            pedido.cambiar_estado(operacion.estado_anterior)
            self._cola.devolver_al_frente(pedido, pedido.urgente)

        return operacion