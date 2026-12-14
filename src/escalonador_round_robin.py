"""Simulador de escalonamento Round Robin (quantum informado pelo usuário)."""

from collections import deque


PID_INICIAL = 100


class Processo:
    def __init__(self, pid, chegada, tempo_cpu):
        if chegada < 0:
            raise ValueError("O tempo de chegada não pode ser negativo.")
        if tempo_cpu <= 0:
            raise ValueError("O tempo de CPU deve ser maior que zero.")
        self.pid = pid
        self.chegada = chegada
        self.tempo_cpu = tempo_cpu
        self.tempo_restante = tempo_cpu
        self.inicio = None
        self.fim = None
        self.espera = 0
        self.turnaround = 0


def escalonamento_round_robin(processos, quantum):
    """Retorna processos concluídos e segmentos (nome, início, fim) do Gantt."""
    if quantum <= 0:
        raise ValueError("O quantum deve ser maior que zero.")
    if not processos:
        raise ValueError("Informe ao menos um processo.")

    ordenados = sorted(processos, key=lambda p: (p.chegada, p.pid))
    fila = deque()
    gantt = []

    def registrar_segmento(nome, inicio, fim):
        if inicio == fim:
            return
        if gantt and gantt[-1][0] == nome and gantt[-1][2] == inicio:
            gantt[-1] = (nome, gantt[-1][1], fim)
        else:
            gantt.append((nome, inicio, fim))

    proximo = 0
    tempo = 0
    concluidos = 0

    while concluidos < len(ordenados):
        while proximo < len(ordenados) and ordenados[proximo].chegada <= tempo:
            fila.append(ordenados[proximo])
            proximo += 1

        if not fila:
            chegada = ordenados[proximo].chegada
            if tempo < chegada:
                gantt.append(("OCIOSO", tempo, chegada))
                tempo = chegada
            continue

        atual = fila.popleft()
        if atual.inicio is None:
            atual.inicio = tempo

        fim_fatia = tempo + min(quantum, atual.tempo_restante)
        # Processos que chegam durante a fatia entram na fila antes do processo
        # interrompido, seguindo a convenção usual do Round Robin.
        while proximo < len(ordenados) and ordenados[proximo].chegada < fim_fatia:
            chegada = ordenados[proximo].chegada
            if chegada > tempo:
                registrar_segmento(f"P{atual.pid}", tempo, chegada)
                atual.tempo_restante -= chegada - tempo
                tempo = chegada
            fila.append(ordenados[proximo])
            proximo += 1

        if tempo < fim_fatia:
            registrar_segmento(f"P{atual.pid}", tempo, fim_fatia)
            atual.tempo_restante -= fim_fatia - tempo
            tempo = fim_fatia

        while proximo < len(ordenados) and ordenados[proximo].chegada <= tempo:
            fila.append(ordenados[proximo])
            proximo += 1

        if atual.tempo_restante == 0:
            atual.fim = tempo
            atual.turnaround = atual.fim - atual.chegada
            atual.espera = atual.turnaround - atual.tempo_cpu
            concluidos += 1
        else:
            fila.append(atual)

    return ordenados, gantt


def gerar_execucao_passo_a_passo(processos, quantum):
    """Reproduz a fila FIFO e retorna (tempo, CPU, fila pronta) por u.t."""
    if quantum <= 0:
        raise ValueError("O quantum deve ser maior que zero.")
    if not processos:
        raise ValueError("Informe ao menos um processo.")

    ordenados = sorted(processos, key=lambda p: (p.chegada, p.pid))
    restantes = {p.pid: p.tempo_cpu for p in ordenados}
    fila = deque()
    trace = []
    proximo = 0
    tempo = 0
    atual = None
    usados = 0
    concluidos = 0

    while concluidos < len(ordenados):
        while proximo < len(ordenados) and ordenados[proximo].chegada <= tempo:
            fila.append(ordenados[proximo])
            proximo += 1

        if atual is None:
            if not fila:
                trace.append((tempo, "OCIOSA", []))
                tempo += 1
                continue
            atual = fila.popleft()
            usados = 0

        trace.append((tempo, f"P{atual.pid}", [f"P{p.pid}" for p in fila]))
        restantes[atual.pid] -= 1
        usados += 1
        tempo += 1

        while proximo < len(ordenados) and ordenados[proximo].chegada <= tempo:
            fila.append(ordenados[proximo])
            proximo += 1

        if restantes[atual.pid] == 0:
            atual = None
            concluidos += 1
        elif usados == quantum:
            fila.append(atual)
            atual = None

    return trace


def mostrar_execucao_passo_a_passo(processos, quantum):
    print("\nSIMULAÇÃO PASSO A PASSO")
    print("=" * 80)
    for tempo, executando, fila in gerar_execucao_passo_a_passo(processos, quantum):
        print(f"Tempo {tempo:>2}: CPU = {executando:<6} | Fila = {fila}")
    print("=" * 80)


def mostrar_resultado(processos, gantt):
    print("\nRESULTADO DO ESCALONAMENTO ROUND ROBIN")
    print(f"{'PID':<6}{'Chegada':<10}{'CPU':<8}{'Início':<10}{'Fim':<8}{'Espera':<10}{'Turnaround':<12}")
    for p in processos:
        print(f"{p.pid:<6}{p.chegada:<10}{p.tempo_cpu:<8}{p.inicio:<10}{p.fim:<8}{p.espera:<10}{p.turnaround:<12}")

    print("\nGANTT")
    print(" | ".join(f"{nome} [{inicio}-{fim}]" for nome, inicio, fim in gantt))
    n = len(processos)
    media_espera = sum(p.espera for p in processos) / n
    media_turnaround = sum(p.turnaround for p in processos) / n
    tempo_total = gantt[-1][2] - gantt[0][1]
    ocioso = sum(fim - inicio for nome, inicio, fim in gantt if nome == "OCIOSO")
    utilizacao = 100 * (tempo_total - ocioso) / tempo_total if tempo_total else 0
    print(f"\nEspera média: {media_espera:.2f}")
    print(f"Turnaround médio: {media_turnaround:.2f}")
    print(f"Utilização da CPU: {utilizacao:.2f}%")


def main():
    print("SIMULADOR ROUND ROBIN")
    n = int(input("Quantidade de processos: "))
    quantum = int(input("Quantum: "))
    if n <= 0:
        raise ValueError("Informe ao menos um processo.")
    processos = []
    for pid in range(n):
        pid_processo = PID_INICIAL + pid
        print(f"\nProcesso P{pid_processo}")
        chegada = int(input("Tempo de chegada: "))
        tempo_cpu = int(input("Tempo de CPU: "))
        processos.append(Processo(pid_processo, chegada, tempo_cpu))
    resultado, gantt = escalonamento_round_robin(processos, quantum)
    mostrar_resultado(resultado, gantt)
    mostrar_execucao_passo_a_passo(resultado, quantum)


if __name__ == "__main__":
    main()
