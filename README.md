# Escalonamento de Processos

Projeto de Sistemas Operacionais que implementa e compara três políticas de escalonamento de CPU: FCFS, SJF preemptivo (SRTF) e Round Robin (RR), com quanta 2 e 4.

## Para avaliação

O artigo final está em [`docs/Artigo_Escalonamento_de_Processos_Round_Robin.pdf`](docs/Artigo_Escalonamento_de_Processos_Round_Robin.pdf). O enunciado original está em [`docs/enunciado.pdf`](docs/enunciado.pdf), e os resultados detalhados estão em [`docs/relatorio.md`](docs/relatorio.md).

A comparação usa a mesma carga nas quatro execuções:

| Processo | Chegada | Tempo de CPU |
|---|---:|---:|
| P100 | 0 | 5 |
| P101 | 1 | 3 |
| P102 | 2 | 1 |
| P103 | 3 | 2 |

### Resultados principais

| Política | Quantum | Espera média | Turnaround médio | Resposta média | CPU | Trocas de contexto |
|---|---:|---:|---:|---:|---:|---:|
| FCFS | — | 4,00 | 6,75 | 4,00 | 100% | 3 |
| SJF preemptivo | — | **2,25** | **5,00** | **0,50** | 100% | 5 |
| Round Robin | 2 | 4,50 | 7,25 | 1,75 | 100% | 6 |
| Round Robin | 4 | 4,75 | 7,50 | 3,25 | 100% | 4 |

Nesta carga, o SJF preemptivo teve as menores médias de espera, retorno e resposta; o FCFS teve menos trocas de contexto; e o RR distribuiu a CPU em fatias, com resposta média menor que a do FCFS para quantum 2. Os resultados valem para esta carga e não definem uma política universalmente melhor.

## Organização do projeto

```text
Escalonador_de_Processo/
├── README.md                         Guia do projeto
├── src/                              Simuladores
│   ├── escalonador_fcfs.py
│   ├── escalonador_sjfp.py
│   └── escalonador_round_robin.py
├── tests/                            Testes automatizados
├── docs/                             Artigo, enunciado e documentação
│   ├── Artigo_Escalonamento_de_Processos_Round_Robin.pdf
│   ├── enunciado.pdf
│   ├── metodologia.tex
│   └── relatorio.md
└── archive/                          Pacote original recebido
```

## Como executar

É necessário ter Python 3. Abra o terminal na pasta do projeto e execute um simulador por vez:

```powershell
python src/escalonador_fcfs.py
python src/escalonador_sjfp.py
python src/escalonador_round_robin.py
```

O Round Robin solicita o quantum antes dos dados dos processos. Nos simuladores interativos, os PIDs começam em 100. Para reproduzir a tabela acima, use os quatro processos listados neste README em todas as políticas e rode o RR uma vez com quantum 2 e outra com quantum 4.

## Como executar os testes

Na pasta raiz do projeto, rode:

```powershell
python -m unittest discover -s tests -v
```

Os testes verificam os resultados das políticas, a ordem de execução, métricas, entradas e a fila passo a passo do Round Robin.

## Métricas usadas

- **Espera:** turnaround menos tempo de CPU.
- **Turnaround:** instante de conclusão menos instante de chegada.
- **Resposta:** primeiro início de execução menos instante de chegada.
- **Utilização da CPU:** tempo ocupado dividido pelo intervalo total simulado.
- **Trocas de contexto:** mudanças entre processos consecutivos no diagrama de Gantt; o custo temporal das trocas não é modelado.