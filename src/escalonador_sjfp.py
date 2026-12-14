class Processo:
    def __init__(self, pid, chegada, tempo_cpu):
        self.pid = pid
        self.chegada = chegada
        self.tempo_cpu = tempo_cpu
        self.tempo_restante = tempo_cpu
        self.inicio = None
        self.fim = 0
        self.espera = 0
        self.turnaround = 0


PID_INICIAL = 100


def escalonamento_sjf_preemptivo(processos):
    tempo_atual = 0
    concluidos = 0
    n = len(processos)
    gantt = []

    while concluidos < n:
        prontos = []

        for p in processos:
            if p.chegada <= tempo_atual and p.tempo_restante > 0:
                prontos.append(p)

        if not prontos:
            if gantt and gantt[-1][0] == "OCIOSO":
                gantt[-1][2] += 1
            else:
                gantt.append(["OCIOSO", tempo_atual, tempo_atual + 1])
            tempo_atual += 1
            continue

        atual = min(prontos, key=lambda p: p.tempo_restante)

        if atual.inicio is None:
            atual.inicio = tempo_atual

        if gantt and gantt[-1][0] == f"P{atual.pid}":
            gantt[-1][2] += 1
        else:
            gantt.append([f"P{atual.pid}", tempo_atual, tempo_atual + 1])

        atual.tempo_restante -= 1
        tempo_atual += 1

        if atual.tempo_restante == 0:
            atual.fim = tempo_atual
            atual.turnaround = atual.fim - atual.chegada
            atual.espera = atual.turnaround - atual.tempo_cpu
            concluidos += 1

    return processos, gantt


def mostrar_tabela(processos):
    print("\n" + "=" * 80)
    print("RESULTADO DO ESCALONAMENTO SJF PREEMPTIVO")
    print("=" * 80)
    print(f"{'PID':<6}{'Chegada':<10}{'Tempo CPU':<12}{'Início':<10}{'Fim':<10}{'Espera':<10}{'Turnaround':<12}")
    print("-" * 80)

    for p in processos:
        print(f"{p.pid:<6}{p.chegada:<10}{p.tempo_cpu:<12}{p.inicio:<10}{p.fim:<10}{p.espera:<10}{p.turnaround:<12}")

    media_espera = sum(p.espera for p in processos) / len(processos)
    media_turnaround = sum(p.turnaround for p in processos) / len(processos)

    print("-" * 80)
    print(f"Média de espera: {media_espera:.2f}")
    print(f"Média de turnaround: {media_turnaround:.2f}")
    print("=" * 80)


def mostrar_gantt(gantt):
    print("\nGRÁFICO DE GANTT")
    print("=" * 80)

    linha_blocos = ""
    linha_tempos = ""

    for i, (nome, inicio, fim) in enumerate(gantt):
        duracao = fim - inicio
        bloco = f" {nome} " * duracao
        linha_blocos += "|" + bloco

        if i == 0:
            linha_tempos += str(inicio)

        linha_tempos += " " * len(bloco) + str(fim)

    linha_blocos += "|"

    print(linha_blocos)
    print(linha_tempos)
    print("=" * 80)


def mostrar_execucao_passo_a_passo(processos, gantt):
    print("\nSIMULAÇÃO PASSO A PASSO")
    print("=" * 80)

    tempo_final = gantt[-1][2]

    for t in range(tempo_final):
        executando = "OCIOSA"

        for nome, inicio, fim in gantt:
            if inicio <= t < fim:
                executando = nome
                break

        prontos = []
        for p in processos:
            if p.chegada > t or p.fim <= t:
                continue
            executado = sum(
                max(0, min(t, fim) - inicio)
                for nome, inicio, fim in gantt
                if nome == f"P{p.pid}" and inicio < t
            )
            restante = p.tempo_cpu - executado
            if restante > 0 and f"P{p.pid}" != executando:
                prontos.append((restante, p.pid))
        prontos.sort(key=lambda item: item[0])
        fila_prontos = [f"P{pid}" for _, pid in prontos]

        print(f"Tempo {t:>2}: CPU = {executando:<6} | Prontos = {fila_prontos}")

    print("=" * 80)


def main():
    print("=" * 80)
    print("SIMULADOR INTERATIVO DE ESCALONAMENTO SJF PREEMPTIVO")
    print("=" * 80)

    n = int(input("Quantos processos deseja inserir? "))

    processos = []

    for i in range(n):
        pid = PID_INICIAL + i
        print(f"\nProcesso {i + 1} (PID = {pid})")
        chegada = int(input("Tempo de chegada: "))
        tempo_cpu = int(input("Tempo de CPU: "))

        processos.append(Processo(pid, chegada, tempo_cpu))

    processos, gantt = escalonamento_sjf_preemptivo(processos)

    mostrar_tabela(processos)
    mostrar_gantt(gantt)
    mostrar_execucao_passo_a_passo(processos, gantt)


if __name__ == "__main__":
    main()
