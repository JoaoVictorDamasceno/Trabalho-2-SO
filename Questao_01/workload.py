import random


def gerar_workload(
    num_curtos: int = 8,
    num_longos: int = 3,
    t1: int = 2,
    t2: int = 8,
    t3: int = 40,
    t4: int = 100,
    chegada_max_curtos: int = 20,
    chegada_max_longos: int = 10,
) -> list[dict]:
   
    workload  = []
    pid_count = 1

    for _ in range(num_curtos):
        bt      = random.randint(t1, t2)
        chegada = random.randint(0, chegada_max_curtos)
        workload.append({"pid": f"P{pid_count:02d}", "arrival_time": chegada, "burst_time": bt})
        pid_count += 1

    for _ in range(num_longos):
        bt      = random.randint(t3, t4)
        chegada = random.randint(0, chegada_max_longos)
        workload.append({"pid": f"P{pid_count:02d}", "arrival_time": chegada, "burst_time": bt})
        pid_count += 1

    return workload
