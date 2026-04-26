import numpy as np

def exibir_sequencia(nome_algoritmo: str, sequencia: list):
    linha = " → ".join(pid for pid, _, _ in sequencia)
    print(f"\n  {nome_algoritmo}: {linha}")


def exibir_tabela(resultados: dict, janela_t: int):
    cab = f"\n| {'Algoritmo':13} | {'Resp. Méd (±std)':18} | {'Retorno Méd (±std)':20} | {'Vazão (T=' + str(janela_t) + ')':14} |"
    sep = "|" + "-" * 15 + "|" + "-" * 20 + "|" + "-" * 22 + "|" + "-" * 16 + "|"

    print(cab)
    print(sep)

    for alg, (proc_list, _) in resultados.items():
        resp  = [p.response_time   for p in proc_list]
        turn  = [p.turnaround_time for p in proc_list]
        vazao = len([p for p in proc_list if p.completion_time <= janela_t])

        print(
            f"| {alg:13} "
            f"| {np.mean(resp):5.1f} (±{np.std(resp):4.1f})   "
            f"| {np.mean(turn):6.1f} (±{np.std(turn):5.1f})    "
            f"| {vazao:14} |"
        )

    print(sep)