import threading
import time
import random

from recursos import Compilador, BancoDados
from fila_global import FilaGlobal
from programador import Programador
from logger import Logger

NUM_PROGRAMADORES    = 5
TEMPO_MIN_COMPILACAO = 1
TEMPO_MAX_COMPILACAO = 3
TEMPO_MIN_DESCANSO   = 1
TEMPO_MAX_DESCANSO   = 4
SEED                 = 42

def main():
    random.seed(SEED)

    logger       = Logger()
    compilador   = Compilador()
    banco        = BancoDados(capacidade=2)
    fila_global  = FilaGlobal()

    programadores = [
        Programador(
            pid=i + 1,
            compilador=compilador,
            banco=banco,
            fila_global=fila_global,
            logger=logger,
            t_min_compilacao=TEMPO_MIN_COMPILACAO,
            t_max_compilacao=TEMPO_MAX_COMPILACAO,
            t_min_descanso=TEMPO_MIN_DESCANSO,
            t_max_descanso=TEMPO_MAX_DESCANSO,
        )
        for i in range(NUM_PROGRAMADORES)
    ]

    print("=" * 60)
    print("   Simulação: Programadores Compartilhando Recursos")
    print("=" * 60)
    print(f"  Programadores : {NUM_PROGRAMADORES}")
    print(f"  Compilador    : 1 por vez")
    print(f"  Banco de dados: até 2 simultâneos")
    print(f"  Seed          : {SEED}")
    print("=" * 60)
    print("  Pressione Ctrl+C para encerrar.\n")

    threads = []
    for p in programadores:
        t = threading.Thread(target=p.executar, daemon=True)
        threads.append(t)
        t.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n[Sistema] Simulação encerrada pelo usuário.")


if __name__ == "__main__":
    main()
