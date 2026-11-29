
import threading
import time

class Monitor:
    def __init__(self):
        self.buffer = []
        self.capacidade = 5
        self.condicao = threading.Condition()

    # Insere um elemento no buffer
    def produzir(self, valor):
        with self.condicao:

            while len(self.buffer) == self.capacidade:
                self.condicao.wait()

            self.buffer.append(valor)

            print(f"Produzido: {valor}")

            self.condicao.notify_all()

    # Retira um elemento do buffer
    def consumir(self):
        with self.condicao:

            while len(self.buffer) == 0:
                self.condicao.wait()

            valor = self.buffer.pop(0)

            print(f"Consumido: {valor}")

            self.condicao.notify_all()

            return valor


class Produtor(threading.Thread):
    def __init__(self, monitor):
        super().__init__()
        self.monitor = monitor

    def run(self):
        for i in range(1, 11):
            self.monitor.produzir(i)
            time.sleep(0.5)


class Consumidor(threading.Thread):
    def __init__(self, monitor):
        super().__init__()
        self.monitor = monitor

    def run(self):
        for i in range(1, 11):
            self.monitor.consumir()
            time.sleep(0.8)


# Programa principal
monitor = Monitor()

produtor = Produtor(monitor)
consumidor = Consumidor(monitor)

produtor.start()
consumidor.start()

produtor.join()
consumidor.join()

print("Processamento finalizado!")
