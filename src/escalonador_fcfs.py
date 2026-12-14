class Processo:
    def __init__(self, pid, chegada, tempo_cpu):
        self.pid = pid
        self.chegada = chegada
        self.tempo_cpu = tempo_cpu
        self.inicio = 0
        self.fim = 0
        self.espera = 0
        self.turnaround = 0


PID_INICIAL = 100


def escalonamento_fcfs(processos):
    processos.sort(key=lambda p: p.chegada)
    tempo_atual = 0

    for p in processos:
        if tempo_atual < p.chegada:
            tempo_atual = p.chegada

        p.inicio = tempo_atual
        p.fim = p.inicio + p.tempo_cpu
        p.espera = p.inicio - p.chegada
        p.turnaround = p.fim - p.chegada

        tempo_atual = p.fim

    return processos


def mostrar_tabela(processos):
    print("\n" + "=" * 80)
    print("RESULTADO DO ESCALONAMENTO FCFS")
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


def mostrar_gantt(processos):
    print("\nGRÁFICO DE GANTT")
    print("=" * 80)

    linha_blocos = ""
    linha_tempos = ""

    tempo_cursor = 0

    for p in processos:
        if tempo_cursor < p.inicio:
            ocioso = p.inicio - tempo_cursor
            bloco_ocioso = " OCIOSO " * ocioso
            linha_blocos += "|" + bloco_ocioso
            if linha_tempos == "":
                linha_tempos += str(tempo_cursor)
            linha_tempos += " " * len(bloco_ocioso) + str(p.inicio)
            tempo_cursor = p.inicio

        bloco = f" P{p.pid} " * p.tempo_cpu
        linha_blocos += "|" + bloco

        if linha_tempos == "":
            linha_tempos += str(p.inicio)

        linha_tempos += " " * len(bloco) + str(p.fim)

        tempo_cursor = p.fim

    linha_blocos += "|"

    print(linha_blocos)
    print(linha_tempos)
    print("=" * 80)


def mostrar_execucao_passo_a_passo(processos):
    print("\nSIMULAÇÃO PASSO A PASSO")
    print("=" * 80)

    tempo_final = max(p.fim for p in processos)

    for t in range(tempo_final):
        executando = None
        for p in processos:
            if p.inicio <= t < p.fim:
                executando = f"P{p.pid}"
                break

        fila = []
        for p in processos:
            if p.chegada <= t and t < p.inicio:
                fila.append(f"P{p.pid}")

        print(f"Tempo {t:>2}: CPU = {executando if executando else 'OCIOSA':<6} | Fila = {fila}")

    print("=" * 80)


def main():
    print("=" * 80)
    print("SIMULADOR INTERATIVO DE ESCALONAMENTO FCFS")
    print("=" * 80)

    n = int(input("Quantos processos deseja inserir? "))

    processos = []

    for i in range(n):
        pid = PID_INICIAL + i
        print(f"\nProcesso {i + 1} (PID = {pid})")
        chegada = int(input("Tempo de chegada: "))
        tempo_cpu = int(input("Tempo de CPU: "))

        processos.append(Processo(pid, chegada, tempo_cpu))

    processos = escalonamento_fcfs(processos)

    mostrar_tabela(processos)
    mostrar_gantt(processos)
    mostrar_execucao_passo_a_passo(processos)


if __name__ == "__main__":
    main()
