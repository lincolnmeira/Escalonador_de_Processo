# Projeto de escalonamento de processos

Simuladores para comparar políticas de escalonamento de CPU com processos definidos por tempo de chegada e duração de CPU.

## Estrutura

```text
Escalonador_de_Processo/
├── README.md
├── src/                 # Simuladores em Python
├── docs/                # Enunciado e relatório
└── archive/             # Arquivo original recebido
```

## Simuladores

- `src/escalonador_fcfs.py`: First Come, First Served (não preemptivo).
- `src/escalonador_sjfp.py`: SJF preemptivo, também conhecido como SRTF.
- `src/escalonador_round_robin.py`: Round Robin preemptivo com quantum configurável.

## Executar

Requer Python 3. Execute os comandos a partir desta pasta do projeto:

```powershell
python src/escalonador_fcfs.py
python src/escalonador_sjfp.py
python src/escalonador_round_robin.py
```

No Round Robin, informe o quantum antes dos processos. Os tempos de chegada devem ser não negativos; o tempo de CPU e o quantum devem ser positivos.

## Documentos

- `docs/enunciado.pdf`: enunciado recebido para o trabalho.
- `docs/relatorio.md`: relatório de comparação em elaboração.
- `archive/projeto_original.zip`: cópia do pacote original recebido.

## Métricas da comparação

- **Espera**: turnaround menos tempo de CPU.
- **Turnaround**: conclusão menos chegada.
- **Resposta**: início da primeira execução menos chegada.
- **Utilização da CPU**: tempo executando processos dividido pelo intervalo total simulado.
- **Trocas de contexto**: mudanças de processo entre segmentos consecutivos do Gantt (sem custo temporal modelado).

Use os mesmos processos para todas as políticas. Os resultados, os valores de quantum testados e a conclusão devem ser registrados em `docs/relatorio.md`.

## Testes automatizados

Os testes cobrem FCFS, SJF preemptivo e Round Robin. Execute a partir da raiz do repositório:

```powershell
python -m unittest discover -s tests -v
```
