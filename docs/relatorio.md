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
| Round Robin | 2 | A preencher | A preencher | A preencher | A preencher | A preencher |
| Round Robin | 4 | A preencher | A preencher | A preencher | A preencher | A preencher |

### Carga de processos

| PID | Chegada | Tempo de CPU |
|---|---:|---:|
| A preencher | A preencher | A preencher |

## 6. Análise e conclusão

**A preencher com base nos resultados:** identificar a política com menor espera média e menor turnaround médio, comparar resposta e número de preempções e explicar como o quantum alterou o comportamento do RR. A conclusão deve indicar qual política foi melhor para a carga e métrica priorizadas; não há um vencedor universal independente do perfil da carga.

## 7. Limitações

Os modelos consideram uma CPU, processos CPU-bound e tempos inteiros. Não modelam operações de E/S, prioridades, bloqueios nem custo real de troca de contexto. A implementação original de SJF preemptivo usa um desempate implícito pela ordem de entrada quando há tempos restantes iguais.
