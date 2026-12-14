class Operacion:
    

    def __init__(self, tipo, dato_afectado, estado_anterior=None):
        self.tipo = tipo
        self.dato_afectado = dato_afectado
        self.estado_anterior = estado_anterior

    
    def mostrar(self):
        """Imprime los datos de la operacion."""
        print(self)

    def __str__(self):
        return ("Operacion: " + str(self.tipo) + " | afecta: " + str(self.dato_afectado)
                + " | estado anterior: " + str(self.estado_anterior))
