# Comparação de políticas de escalonamento de CPU

Os resultados abaixo usam a mesma carga do enunciado em todas as políticas. Para Round Robin foram avaliados quanta 2 e 4.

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
| FCFS | — | 4,00 | 6,75 | 4,00 | 100% | 3 |
| SJF preemptivo | — | 2,25 | 5,00 | 0,50 | 100% | 5 |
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

Para FCFS, o Gantt foi `P0(0–5) → P1(5–8) → P2(8–9) → P3(9–11)`. As esperas por processo foram 0, 4, 6 e 6; os turnarounds foram 5, 7, 7 e 8. As médias reproduzem os valores observados na simulação do usuário: espera 4,00 e turnaround 6,75.

Para SJF preemptivo, o Gantt foi `P0(0–1) → P1(1–2) → P2(2–3) → P1(3–5) → P3(5–7) → P0(7–11)`. As esperas foram P0=6, P1=1, P2=0 e P3=2; os turnarounds foram P0=11, P1=4, P2=1 e P3=4. As médias coincidem com a simulação mostrada: espera 2,25 e turnaround 5,00.

### Testes automatizados

A suíte usa `unittest` e cobre resultados de FCFS, SJF preemptivo e Round Robin sobre a carga do enunciado, além de cenários específicos para Round Robin. Execute na raiz do repositório com `python -m unittest discover -s tests -v`. **Resultado: 9 testes aprovados.**

| Caso | Verificação | Resultado |
|---|---|---|
| FCFS com carga do enunciado | Gantt, espera média, turnaround, resposta, utilização e trocas | Aprovado |
| SJF preemptivo com carga do enunciado | Gantt, espera média, turnaround, resposta, utilização e trocas | Aprovado |
| Round Robin com carga do enunciado | Gantt e métricas para quantum 2 e quantum 4 | Aprovado |
| RR com chegadas simultâneas | Ordem das fatias e métricas por processo | Aprovado |
| RR com chegada durante uma fatia | Recém-chegado entra na fila antes do processo preemptado | Aprovado |
| RR com intervalos ociosos | Intervalos sem processos prontos aparecem no Gantt | Aprovado |
| RR com quantum maior que o burst | Processo termina sem ser preemptado | Aprovado |
| RR com entradas inválidas | Quantum zero e carga vazia são rejeitados | Aprovado |

## 6. Análise e conclusão

Nesta carga, SJF preemptivo obteve as menores médias de espera (2,25), turnaround (5,00) e resposta (0,50). FCFS teve menos trocas de contexto (3), enquanto todos os métodos mantiveram a CPU ocupada em 100% do intervalo. O Round Robin com quantum 2 apresentou médias melhores de espera, turnaround e resposta do que com quantum 4, mas produziu mais trocas (6 contra 4). Assim, SJF preemptivo foi o melhor para reduzir os tempos médios nesta carga; FCFS gerou menos mudanças de processo. Essa conclusão depende dos quatro processos avaliados e não estabelece um vencedor para todas as cargas.

## 7. Limitações

Os modelos consideram uma CPU, processos CPU-bound e tempos inteiros. Não modelam operações de E/S, prioridades, bloqueios nem custo real de troca de contexto. A implementação original de SJF preemptivo usa um desempate implícito pela ordem de entrada quando há tempos restantes iguais.
