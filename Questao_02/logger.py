import threading
import time

CORES = [
    "\033[94m",  # azul
    "\033[92m",  # verde
    "\033[93m",  # amarelo
    "\033[95m",  # magenta
    "\033[96m",  # ciano
]
RESET = "\033[0m"
NEGRITO = "\033[1m"

class Logger:
    def __init__(self):
        self._lock = threading.Lock() 
        self._inicio = time.time()

    def log(self, nome: str, mensagem: str):
        try:
            idx = int(nome.split("-")[1]) - 1
        except (IndexError, ValueError):
            idx = 0

        cor = CORES[idx % len(CORES)]
        tempo = time.time() - self._inicio

        linha = f"[{tempo:6.2f}s] {cor}{NEGRITO}{nome:8}{RESET}{cor}  ▸  {mensagem}{RESET}"

        with self._lock:
            print(linha, flush=True)