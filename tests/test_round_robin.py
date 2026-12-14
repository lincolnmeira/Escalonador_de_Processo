import unittest

from src.escalonador_round_robin import (
    Processo,
    escalonamento_round_robin,
    gerar_execucao_passo_a_passo,
)


class TestRoundRobin(unittest.TestCase):
    def test_processos_com_chegada_simultanea_e_metricas(self):
        processos = [
            Processo("A", 0, 5),
            Processo("B", 0, 3),
            Processo("C", 0, 1),
        ]

        resultado, gantt = escalonamento_round_robin(processos, quantum=2)

        self.assertEqual(
            gantt,
            [("PA", 0, 2), ("PB", 2, 4), ("PC", 4, 5),
             ("PA", 5, 7), ("PB", 7, 8), ("PA", 8, 9)],
        )
        por_pid = {p.pid: p for p in resultado}
        self.assertEqual(
            {pid: (p.inicio, p.fim, p.espera, p.turnaround)
             for pid, p in por_pid.items()},
            {"A": (0, 9, 4, 9), "B": (2, 8, 5, 8), "C": (4, 5, 4, 5)},
        )

    def test_chegada_durante_fatia_entra_antes_do_retorno(self):
        processos = [Processo("A", 0, 4), Processo("B", 1, 1)]

        resultado, gantt = escalonamento_round_robin(processos, quantum=3)

        self.assertEqual(gantt, [("PA", 0, 3), ("PB", 3, 4), ("PA", 4, 5)])
        por_pid = {p.pid: p for p in resultado}
        self.assertEqual((por_pid["B"].inicio, por_pid["B"].fim), (3, 4))

    def test_intervalos_ociosos_e_mudanca_de_chegada(self):
        processos = [Processo("A", 2, 1), Processo("B", 6, 2)]

        _, gantt = escalonamento_round_robin(processos, quantum=1)

        self.assertEqual(
            gantt,
            [("OCIOSO", 0, 2), ("PA", 2, 3), ("OCIOSO", 3, 6), ("PB", 6, 8)],
        )

    def test_quantum_maior_que_burst(self):
        processos = [Processo("A", 0, 2), Processo("B", 0, 1)]

        _, gantt = escalonamento_round_robin(processos, quantum=5)

        self.assertEqual(gantt, [("PA", 0, 2), ("PB", 2, 3)])

    def test_rejeita_quantum_invalido_e_carga_vazia(self):
        with self.assertRaises(ValueError):
            escalonamento_round_robin([Processo("A", 0, 1)], quantum=0)
        with self.assertRaises(ValueError):
            escalonamento_round_robin([], quantum=1)

    def test_passo_a_passo_mostra_fila_fifo_com_pids_desde_100(self):
        processos = [
            Processo(100, 0, 5),
            Processo(101, 1, 3),
            Processo(102, 2, 1),
            Processo(103, 3, 2),
        ]

        trace = gerar_execucao_passo_a_passo(processos, quantum=2)

        self.assertEqual(
            trace[:5],
            [
                (0, "P100", []),
                (1, "P100", ["P101"]),
                (2, "P101", ["P102", "P100"]),
                (3, "P101", ["P102", "P100", "P103"]),
                (4, "P102", ["P100", "P103", "P101"]),
            ],
        )
        gantt = [
            ("P100", 0, 2), ("P101", 2, 4), ("P102", 4, 5),
            ("P100", 5, 7), ("P103", 7, 9), ("P101", 9, 10),
            ("P100", 10, 11),
        ]
        for tempo, cpu, _ in trace:
            esperado = next(
                (nome for nome, inicio, fim in gantt if inicio <= tempo < fim),
                "OCIOSA",
            )
            self.assertEqual(cpu, esperado)


if __name__ == "__main__":
    unittest.main()
