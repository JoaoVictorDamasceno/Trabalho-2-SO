import random
import time
from collections import deque

from tqdm import tqdm

from processo import Processo

TICKS_POR_SEGUNDO = 80  # velocidade da simulação — reduza para mais lento


def _sleep_bloco(bloco: int):
    time.sleep(bloco / TICKS_POR_SEGUNDO)


# --- ROUND ROBIN ---

def simular_rr(workload_data: list[dict], quantum: int, cs_cost: int) -> list:
    processos = [Processo(p["pid"], p["arrival_time"], p["burst_time"]) for p in workload_data]
    processos.sort(key=lambda x: x.arrival_time)

    tempo_atual   = 0
    fila          = deque()
    concluidos    = []
    nao_iniciados = processos[:]
    total_burst   = sum(p.burst_time for p in processos)
    sequencia     = []

    with tqdm(total=total_burst, desc=f"RR (q={quantum:2})", unit="tick", leave=True, colour="blue") as pbar:
        while len(concluidos) < len(processos):

            while nao_iniciados and nao_iniciados[0].arrival_time <= tempo_atual:
                fila.append(nao_iniciados.pop(0))

            if not fila:
                tempo_atual = nao_iniciados[0].arrival_time
                continue

            atual = fila.popleft()
            tempo_atual += cs_cost

            while nao_iniciados and nao_iniciados[0].arrival_time <= tempo_atual:
                fila.append(nao_iniciados.pop(0))

            if atual.first_run_time == -1:
                atual.first_run_time = tempo_atual
                atual.response_time  = tempo_atual - atual.arrival_time

            exec_time   = min(atual.remaining_time, quantum)
            inicio_slot = tempo_atual

            while exec_time > 0:
                if nao_iniciados:
                    ate_chegada = nao_iniciados[0].arrival_time - tempo_atual
                else:
                    ate_chegada = exec_time

                bloco = min(exec_time, max(1, ate_chegada))
                atual.remaining_time -= bloco
                tempo_atual          += bloco
                exec_time            -= bloco

                _sleep_bloco(bloco)
                pbar.update(bloco)

                while nao_iniciados and nao_iniciados[0].arrival_time <= tempo_atual:
                    fila.append(nao_iniciados.pop(0))

            sequencia.append((atual.pid, inicio_slot, tempo_atual))

            if atual.remaining_time == 0:
                atual.completion_time = tempo_atual
                atual.turnaround_time = tempo_atual - atual.arrival_time
                concluidos.append(atual)
            else:
                fila.append(atual)

    return concluidos, sequencia


# --- SRTF ---

def simular_srtf(workload_data: list[dict], cs_cost: int) -> list:
    processos   = [Processo(p["pid"], p["arrival_time"], p["burst_time"]) for p in workload_data]
    processos.sort(key=lambda x: x.arrival_time)

    tempo_atual = 0
    concluidos  = []
    ultimo_pid  = None
    total_burst = sum(p.burst_time for p in processos)
    sequencia   = []
    inicio_slot = 0

    with tqdm(total=total_burst, desc="SRTF          ", unit="tick", leave=True, colour="green") as pbar:
        while len(concluidos) < len(processos):

            disponiveis = [
                p for p in processos
                if p.arrival_time <= tempo_atual and p.remaining_time > 0
            ]

            if not disponiveis:
                proximos = [p for p in processos if p.remaining_time > 0]
                tempo_atual = min(p.arrival_time for p in proximos)
                continue

            menor_restante = min(p.remaining_time for p in disponiveis)
            candidatos     = [p for p in disponiveis if p.remaining_time == menor_restante]
            escolhido      = random.choice(candidatos)

            if ultimo_pid is not None and escolhido.pid != ultimo_pid:
                sequencia.append((ultimo_pid, inicio_slot, tempo_atual))
                tempo_atual += cs_cost
                ultimo_pid   = escolhido.pid
                inicio_slot  = tempo_atual
                continue

            if escolhido.first_run_time == -1:
                escolhido.first_run_time = tempo_atual
                escolhido.response_time  = tempo_atual - escolhido.arrival_time

            if ultimo_pid != escolhido.pid:
                inicio_slot = tempo_atual

            proximas_chegadas = [
                p.arrival_time for p in processos
                if p.arrival_time > tempo_atual and p.remaining_time > 0
            ]

            ate_chegada = min(proximas_chegadas) - tempo_atual if proximas_chegadas else escolhido.remaining_time
            bloco       = max(1, min(escolhido.remaining_time, ate_chegada))

            escolhido.remaining_time -= bloco
            tempo_atual              += bloco

            _sleep_bloco(bloco)
            pbar.update(bloco)
            ultimo_pid = escolhido.pid

            if escolhido.remaining_time == 0:
                sequencia.append((escolhido.pid, inicio_slot, tempo_atual))
                escolhido.completion_time = tempo_atual
                escolhido.turnaround_time = tempo_atual - escolhido.arrival_time
                concluidos.append(escolhido)
                ultimo_pid = None

    return concluidos, sequencia