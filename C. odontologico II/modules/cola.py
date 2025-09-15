from collections import deque
from datetime import datetime

class ColaAtencion:
    def __init__(self):
        self.cola = deque()

    def agregar(self, cliente):
        """
        Solo agrega clientes con servicio 'Extracción' y prioridad 'Urgente'.
        Se mantiene la cola ordenada por fecha.
        """
        if cliente.tipo_servicio.lower() == "extracción" and cliente.prioridad.lower() == "urgente":
            self.cola.append(cliente)
            # Ordenar la cola por fecha más próxima
            self.cola = deque(sorted(self.cola, key=lambda c: datetime.strptime(c.fecha_cita, "%d-%m-%Y")))

    def atender(self):
        """
        Atiende (elimina y devuelve) al siguiente cliente en la cola.
        """
        if self.esta_vacia():
            return None
        return self.cola.popleft()

    def mostrar_cola(self):
        """
        Devuelve la lista de clientes en la cola en orden de atención.
        """
        return list(self.cola)

    def esta_vacia(self):
        return len(self.cola) == 0
