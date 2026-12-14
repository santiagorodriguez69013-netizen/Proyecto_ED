from enum import Enum


class EstadoPedido(Enum):
    """Estados posibles de un pedido."""
    EN_ESPERA = "En espera"
    ASIGNADO = "Asignado"
    ENTREGADO = "Entregado"
    CANCELADO = "Cancelado"


class Pedido:
    """Un pedido de domicilio hecho por un cliente."""

    def __init__(self, id, codigo_cliente, descripcion, valor,
                 barrio_destino, urgente=False):
        self.id = id
        self.codigo_cliente = codigo_cliente
        self.descripcion = descripcion
        self.valor = valor
        self.barrio_destino = barrio_destino
        self.urgente = urgente
        self.estado = EstadoPedido.EN_ESPERA

    # O(1)
    def cambiar_estado(self, nuevo_estado):
        """Cambia el estado del pedido."""
        self.estado = nuevo_estado

    # O(1)
    def mostrar(self):
        """Imprime el pedido."""
        print(self)

    def __str__(self):
        if self.urgente:
            tipo = "URGENTE"
        else:
            tipo = "normal"
        return ("Pedido #" + str(self.id) + " | cliente " + str(self.codigo_cliente)
                + " | " + self.descripcion + " | $" + str(self.valor)
                + " | " + self.barrio_destino + " | " + tipo
                + " | " + self.estado.value)
