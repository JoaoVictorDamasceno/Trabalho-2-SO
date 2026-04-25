import threading
import queue

class FilaGlobal:

    def __init__(self):
        self._fila = queue.Queue()
        
        self._lock = threading.Lock()

    def entrar(self):
        meu_evento = threading.Event()

        with self._lock:
            fila_vazia = self._fila.empty()
            self._fila.put(meu_evento)
            
            if fila_vazia:
                meu_evento.set()

        meu_evento.wait()

    def proximo(self):
        with self._lock:
            self._fila.get()

            if not self._fila.empty():
                proximo_evento = self._fila.queue[0]
                proximo_evento.set()