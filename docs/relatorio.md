# Comparação de políticas de escalonamento de CPU

> **Rascunho de trabalho.** Os resultados numéricos e a conclusão devem ser preenchidos após executar as três políticas com a mesma carga de processos. Não se deve declarar um algoritmo vencedor sem fixar essa carga e o quantum do Round Robin.

## 1. Objetivo

Implementar e comparar políticas de escalonamento de CPU, observando como cada uma atende processos com tempos de chegada e duração diferentes. O projeto já contém FCFS e SJF preemptivo; Round Robin foi adicionado como terceira alternativa.

## 2. Políticas

- **FCFS** (*First Come, First Served*): executa pela ordem de chegada, sem preempção.
- **SJF preemptivo / SRTF** (*Shortest Remaining Time First*): escolhe o processo pronto com menor tempo restante e pode interromper o processo atual.
- **Round Robin (RR)**: distribui a CPU em fatias de tamanho `quantum`; processos não concluídos retornam ao fim da fila.

## 3. Métricas

Para cada processo, `espera = turnaround - tempo de CPU` e `turnaround = fim - chegada`. A espera média e o turnaround médio serão calculados sobre todos os processos. A utilização será `100 × (tempo ocupado / intervalo total simulado)`. Também será avaliado o tempo médio de resposta, `primeiro início - chegada`, relevante para interatividade. Número de trocas de contexto pode ser contado pelas mudanças entre processos consecutivos no diagrama de Gantt; a simulação não inclui custo temporal de troca.

## 4. Método experimental

1. Definir uma carga fixa com processos CPU-bound variados e tempos de chegada, incluindo chegadas simultâneas e escalonadas.
2. Executar FCFS, SJF preemptivo e RR sobre cópias idênticas da carga.
3. Para RR, registrar o quantum e repetir com valores distintos (por exemplo, 2 e 4 unidades), pois o resultado depende desse parâmetro.
4. Registrar métricas e diagramas de Gantt e discutir as diferenças, incluindo possíveis trade-offs entre espera, resposta e justiça.

## 5. Resultados

| Política | Quantum | Espera média | Turnaround médio | Resposta média | Utilização | Trocas de contexto |
|---|---:|---:|---:|---:|---:|---:|
| FCFS | — | A preencher | A preencher | A preencher | A preencher | A preencher |
| SJF preemptivo | — | A preencher | A preencher | A preencher | A preencher | A preencher |
| Round Robin | 2 | 4,50 | 7,25 | 1,75 | 100% | 6 |
| Round Robin | 4 | 4,75 | 7,50 | 3,25 | 100% | 4 |

### Carga de processos

| PID | Chegada | Tempo de CPU |
|---|---:|---:|
| P0 | 0 | 5 |
| P1 | 1 | 3 |
| P2 | 2 | 1 |
| P3 | 3 | 2 |

Com quantum 2, o Gantt foi `P0(0–2) → P1(2–4) → P2(4–5) → P0(5–7) → P3(7–9) → P1(9–10) → P0(10–11)`. As esperas foram P0=6, P1=6, P2=2 e P3=4; os turnarounds foram P0=11, P1=9, P2=3 e P3=6.

Com quantum 4, o Gantt foi `P0(0–4) → P1(4–7) → P2(7–8) → P3(8–10) → P0(10–11)`. As esperas foram P0=6, P1=3, P2=5 e P3=5; os turnarounds foram P0=11, P1=6, P2=6 e P3=7. Esses tempos de conclusão, espera e turnaround correspondem aos exibidos na imagem enviada. Nos dois quanta a CPU permaneceu ocupada durante todo o intervalo.

### Testes funcionais automatizados do Round Robin

Foi criada uma suíte com `unittest` em `tests/test_round_robin.py`. Execução: `python -m unittest discover -s tests -v`. **Resultado: 5 testes aprovados.**

| Caso | Verificação | Resultado |
|---|---|---|
| Chegadas simultâneas | Ordem das fatias e métricas de conclusão, espera e turnaround | Aprovado |
| Chegada durante uma fatia | Processo recém-chegado entra na fila antes do processo preemptado | Aprovado |
| CPU ociosa | Intervalos sem processos prontos são representados no Gantt | Aprovado |
| Quantum maior que o burst | Processo termina sem ser preemptado | Aprovado |
| Entradas inválidas | Quantum zero e lista de processos vazia são rejeitados | Aprovado |

## 6. Análise e conclusão

**Parcial:** para a carga do enunciado, quantum 2 teve menor espera média (4,50 contra 4,75) e menor turnaround médio (7,25 contra 7,50) que quantum 4. Já quantum 4 teve menos mudanças entre processos (4 contra 6). Ambos mantiveram 100% de utilização. Essa comparação descreve apenas os dois quanta do Round Robin; FCFS e SJF preemptivo ainda precisam ser executados com a mesma carga antes de concluir qual política foi melhor no geral.

## 7. Limitações

Os modelos consideram uma CPU, processos CPU-bound e tempos inteiros. Não modelam operações de E/S, prioridades, bloqueios nem custo real de troca de contexto. A implementação original de SJF preemptivo usa um desempate implícito pela ordem de entrada quando há tempos restantes iguais.
