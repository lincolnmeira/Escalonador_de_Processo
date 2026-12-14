import unittest

from src.escalonador_fcfs import Processo as ProcessoFCFS, escalonamento_fcfs
from src.escalonador_sjfp import Processo as ProcessoSJF, escalonamento_sjf_preemptivo
from src.escalonador_round_robin import Processo as ProcessoRR, escalonamento_round_robin


CARGA_ENUNCIADO = [(0, 5), (1, 3), (2, 1), (3, 2)]


def metricas(processos, gantt):
    n = len(processos)
    primeiro_tempo = min(inicio for _, inicio, _ in gantt)
    ultimo_tempo = max(fim for _, _, fim in gantt)
    ocioso = sum(fim - inicio for nome, inicio, fim in gantt if nome == "OCIOSO")
    trocas = sum(1 for anterior, atual in zip(gantt, gantt[1:])
                 if anterior[0] != atual[0]
                 and anterior[0] != "OCIOSO"
                 and atual[0] != "OCIOSO")
    return (
        sum(p.espera for p in processos) / n,
        sum(p.turnaround for p in processos) / n,
        sum(p.inicio - p.chegada for p in processos) / n,
        100 * ((ultimo_tempo - primeiro_tempo - ocioso) / (ultimo_tempo - primeiro_tempo)),
        trocas,
    )


class TestComparacaoCargaEnunciado(unittest.TestCase):
    def test_fcfs_carga_enunciado(self):
        processos = [ProcessoFCFS(100 + i, chegada, cpu)
                     for i, (chegada, cpu) in enumerate(CARGA_ENUNCIADO)]

        concluidos = escalonamento_fcfs(processos)
        gantt = [(f"P{p.pid}", p.inicio, p.fim) for p in concluidos]

        self.assertEqual(gantt, [("P100", 0, 5), ("P101", 5, 8), ("P102", 8, 9), ("P103", 9, 11)])
        self.assertEqual(metricas(concluidos, gantt), (4.0, 6.75, 4.0, 100.0, 3))

    def test_sjf_preemptivo_carga_enunciado(self):
        processos = [ProcessoSJF(100 + i, chegada, cpu)
                     for i, (chegada, cpu) in enumerate(CARGA_ENUNCIADO)]

        concluidos, gantt = escalonamento_sjf_preemptivo(processos)

        gantt = [tuple(segmento) for segmento in gantt]
        self.assertEqual(
            gantt,
            [("P100", 0, 1), ("P101", 1, 2), ("P102", 2, 3),
             ("P101", 3, 5), ("P103", 5, 7), ("P100", 7, 11)],
        )
        self.assertEqual(metricas(concluidos, gantt), (2.25, 5.0, 0.5, 100.0, 5))

    def test_round_robin_quantum_2_carga_enunciado(self):
        processos = [ProcessoRR(100 + i, chegada, cpu)
                     for i, (chegada, cpu) in enumerate(CARGA_ENUNCIADO)]

        concluidos, gantt = escalonamento_round_robin(processos, quantum=2)

        self.assertEqual(
            gantt,
            [("P100", 0, 2), ("P101", 2, 4), ("P102", 4, 5), ("P100", 5, 7),
             ("P103", 7, 9), ("P101", 9, 10), ("P100", 10, 11)],
        )
        self.assertEqual(metricas(concluidos, gantt), (4.5, 7.25, 1.75, 100.0, 6))

    def test_round_robin_quantum_4_carga_enunciado(self):
        processos = [ProcessoRR(100 + i, chegada, cpu)
                     for i, (chegada, cpu) in enumerate(CARGA_ENUNCIADO)]

        concluidos, gantt = escalonamento_round_robin(processos, quantum=4)

        self.assertEqual(
            gantt,
            [("P100", 0, 4), ("P101", 4, 7), ("P102", 7, 8),
             ("P103", 8, 10), ("P100", 10, 11)],
        )
        self.assertEqual(metricas(concluidos, gantt), (4.75, 7.5, 3.25, 100.0, 4))


if __name__ == "__main__":
    unittest.main()
