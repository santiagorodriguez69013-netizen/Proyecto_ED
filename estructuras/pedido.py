from enum import Enum

class EstadoPedido(Enum):
    En_espera = "En espera"
    Asignado = "Asignado"
    Entregado = "Entregado"
    Cancelado = "Cancelado"

class Pedido:
    def __init__(self, id, codigo_cliente, descripcion, valor,
                 barrio_destino, urgente=False):

        self.id = id
        self.codigo_cliente = codigo_cliente
        self.descripcion = descripcion
        self.valor = valor
        self.barrio_destino = barrio_destino
        self.urgente = urgente
        self.estado = EstadoPedido.En_espera

    def cambiar_estado(self, nuevo_estado):
        if isinstance(nuevo_estado, EstadoPedido):
            self.estado = nuevo_estado
            return True

        return False

    def mostrar(self):
        print("ID:", self.id)
        print("Cliente:", self.codigo_cliente)
        print("Descripcion:", self.descripcion)
        print("Valor:", self.valor)
        print("Barrio:", self.barrio_destino)
        print("Urgente:", self.urgente)
        print("Estado:", self.estado.value)