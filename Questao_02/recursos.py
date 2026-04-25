import threading

class Compilador:
    def __init__(self):
        self._sem = threading.Semaphore(1)

    def adquirir(self):
        self._sem.acquire()

    def liberar(self):
        self._sem.release()

class BancoDados:
    def __init__(self, capacidade: int = 2):
        self.capacidade = capacidade
        self._sem = threading.Semaphore(capacidade)

    def adquirir(self):
        self._sem.acquire()

    def liberar(self):
        self._sem.release()
