import random
import numpy as np

from workload import gerar_workload
from escalonador import simular_rr, simular_srtf
from metricas import exibir_sequencia, exibir_tabela

CONFIG = {
    "spec_version": "1.0",
    "challenge_id": "rr_srtf_preemptivo_demo",
    "metadata": {
        "context_switch_cost":  1,
        "throughput_window_T":  150,
        "algorithms":           ["RR", "SRTF"],
        "rr_quantums":          [2, 10, 40],
    },
    "workload": {
        "time_unit":  "ticks",
        "num_curtos": 8,
        "num_longos": 3,
        "T1": 2,  "T2": 8,
        "T3": 40, "T4": 100,
    },
}


SEED = 42
random.seed(SEED)
np.random.seed(SEED)


def main():
    meta     = CONFIG["metadata"]
    wl_cfg   = CONFIG["workload"]
    cs_cost  = meta["context_switch_cost"]
    janela_t = meta["throughput_window_T"]
    quantums = meta["rr_quantums"]

    workload = gerar_workload(
        num_curtos        = wl_cfg["num_curtos"],
        num_longos        = wl_cfg["num_longos"],
        t1                = wl_cfg["T1"],
        t2                = wl_cfg["T2"],
        t3                = wl_cfg["T3"],
        t4                = wl_cfg["T4"],
    )

    print("=" * 60)
    print("   Simulação: Escalonamento RR vs SRTF")
    print("=" * 60)
    print(f"  Processos curtos : {wl_cfg['num_curtos']}  (burst em [{wl_cfg['T1']}, {wl_cfg['T2']}])")
    print(f"  Processos longos : {wl_cfg['num_longos']}  (burst em [{wl_cfg['T3']}, {wl_cfg['T4']}])")
    print(f"  Custo de contexto: {cs_cost} tick")
    print(f"  Janela de vazão  : T = {janela_t}")
    print(f"  Quantums (RR)    : {quantums}")
    print(f"  Seed             : {SEED}")
    print("=" * 60)

    print(f"\n--- Workload Gerado ({len(workload)} processos) ---")
    for p in sorted(workload, key=lambda x: x["arrival_time"]):
        print(f"  ID: {p['pid']} | Chegada: {p['arrival_time']:3} | Burst: {p['burst_time']:3}")

    print("\nSimulando...\n")

    resultados = {}

    # SRTF
    concluidos, seq = simular_srtf(workload, cs_cost)
    resultados["SRTF"] = (concluidos, seq)
    exibir_sequencia("SRTF", seq)

    # RR para cada quantum
    for q in quantums:
        concluidos, seq = simular_rr(workload, q, cs_cost)
        resultados[f"RR (q={q})"] = (concluidos, seq)
        exibir_sequencia(f"RR (q={q})", seq)

    print("\n" + "=" * 60)
    print("   Resultados Comparativos")
    print("=" * 60)
    exibir_tabela(resultados, janela_t)


if __name__ == "__main__":
    main()