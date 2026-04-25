import time
import random

from recursos import Compilador, BancoDados
from fila_global import FilaGlobal
from logger import Logger

class Programador:

    def __init__(
        self,
        pid: int,
        compilador: Compilador,
        banco: BancoDados,
        fila_global: FilaGlobal,
        logger: Logger,
        t_min_compilacao: float,
        t_max_compilacao: float,
        t_min_descanso: float,
        t_max_descanso: float,
    ):
        self.pid = pid
        self.nome = f"Prog-{pid}"
        self.compilador = compilador
        self.banco = banco
        self.fila_global = fila_global
        self.logger = logger
        self.t_min_compilacao = t_min_compilacao
        self.t_max_compilacao = t_max_compilacao
        self.t_min_descanso = t_min_descanso
        self.t_max_descanso = t_max_descanso

    def executar(self):
        while True:
            self._tentar_compilar()
            self._descansar()

    def _tentar_compilar(self):
        self.logger.log(self.nome, "AGUARDANDO vez na fila...")
        self.fila_global.entrar()

        self.logger.log(self.nome, "VEZ CHEGOU | ESPERANDO banco de dados...")
        self.banco.adquirir()

        self.logger.log(self.nome, "TEM banco | ESPERANDO compilador...")
        self.compilador.adquirir()

        self.fila_global.proximo()

        duracao = random.uniform(self.t_min_compilacao, self.t_max_compilacao)
        self.logger.log(self.nome, f"COMPILANDO (duração: {duracao:.1f}s) ← banco + compilador ocupados")
        time.sleep(duracao)

        self.compilador.liberar()
        self.banco.liberar()
        self.logger.log(self.nome, "COMPILAÇÃO CONCLUÍDA → recursos liberados")

    def _descansar(self):
        duracao = random.uniform(self.t_min_descanso, self.t_max_descanso)
        self.logger.log(self.nome, f"DESCANSANDO por {duracao:.1f}s...")
        time.sleep(duracao)
