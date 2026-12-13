class Operacion:
    def __init__(self, tipo, dato, estado_anterior=None):
        self.tipo = tipo
        self.dato = dato
        self.estado_anterior = estado_anterior

    def mostrar(self):
        print("Tipo de operacion:", self.tipo)
        print("Dato afectado:", self.dato)
        print("Estado anterior:", self.estado_anterior)