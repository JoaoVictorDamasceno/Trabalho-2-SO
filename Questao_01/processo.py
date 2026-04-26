class Processo:

    def __init__(self, pid: str, arrival_time: int, burst_time: int):
        self.pid            = pid
        self.arrival_time   = arrival_time
        self.burst_time     = burst_time
        self.remaining_time = burst_time
        self.first_run_time = -1
        self.completion_time  = -1
        self.response_time    = -1
        self.turnaround_time  = -1

    def __repr__(self):
        return f"{self.pid}(Restante:{self.remaining_time})"
