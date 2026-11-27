# Especificação da escala 12x36

## Objetivo

Gerar uma escala contínua para um posto de vigilância 24 horas, distribuindo
plantões diurnos e noturnos entre quatro turmas. O modelo aproxima a jornada
12x36 e explicita os intervalos nas inversões.

## Escopo

O modelo cobre um posto, quatro turmas e dois turnos por dia. A geração
seleciona um ano civil como recorte de um ciclo permanente. A saída registra
somente os plantões previstos.

## Entradas

Configuração em TOML, selecionada por `CONFIG` no Makefile.

| Chave | Tipo e significado | Exemplo |
|---|---|---|
| `data_referencia_inicial` | Texto no formato `AAAA/MM/DD`, âncora do ciclo | `"2026/12/26"` |
| `dias_ciclo_inversao` | Inteiro positivo em dias corridos | `14` |
| `ano_geracao_escala` | Inteiro indicando o ano civil a exportar | `2027` |
| `arquivo_saida` | Caminho de saída relativo à raiz do projeto | `"results/escala.csv"` |

## Condições iniciais

Na data de referência, B ocupa o plantão diurno e A, o noturno. No dia
seguinte, entra a dupla C/D. Na configuração de exemplo, D faz o diurno e
C, o noturno. As duplas são fixas. O turno diurno vai de
06:00 a 18:00 e o noturno vai de 18:00 a 06:00 do dia seguinte, em hora
civil local. A data associada ao turno é a do seu início.

## Equações

Para uma data `d`, seja `n = (d - data_referencia_inicial).days` a diferença
inteira em dias, e `L = dias_ciclo_inversao`.

- `p = n mod 2` seleciona A/B quando vale 0 e C/D quando vale 1.
- `c = floor(n / L) mod 2` seleciona a orientação dos turnos.
- Para `c = 0`, os pares ordenados (diurno, noturno) são (B, A) e (D, C).
  Para `c = 1`, a ordem se inverte dentro do par escolhido por `p`.
- O descanso de uma turma é a diferença, em horas, entre o início do plantão
  seguinte e o término do anterior. As horas são calculadas no modelo de
  relógio civil com plantões de 12 horas.

## Método numérico

Usar enumeração discreta e determinística, em passos de um dia civil, de
1º de janeiro a 31 de dezembro do ano solicitado, inclusive. Para cada data,
calcular o deslocamento desde a referência e aplicar as equações com divisão
inteira por piso e módulo. Emitir o diurno antes do noturno. A aritmética
de calendário inclui o dia extra em anos bissextos. A divisão por piso
mantém a fase definida inclusive para deslocamentos negativos.

## Saída

`results/escala.csv`, em UTF-8, com cabeçalho exato `data,turno,turma`.
Usar data no formato brasileiro `DD/MM/AAAA`, turno `diurno` ou `noturno` e turma `A`,
`B`, `C` ou `D`. Cada linha representa um plantão de 12 horas.

## Validações

Validar o TOML e os tipos antes da geração. A data deve existir no calendário
e corresponder ao formato especificado. O ciclo deve ser maior que zero.
O ano deve estar entre 1 e 9998, de modo que o término do último turno
também seja representável pelo calendário do Python. O caminho deve
corresponder a `results/escala.csv`.

Conferir a cobertura, a ordem das linhas e as equipes em torno de uma
inversão, da virada do ano e de 29 de fevereiro. Para avaliar equilíbrio,
contar plantões por turma, turno e mês, além de sábados, domingos e feriados
na data de início. A contagem de feriados depende de um calendário aplicável
ao posto e não altera a seleção das turmas.

## Erros

TOML ilegível ou inválido, chave obrigatória ausente, valor inválido ou falha
de escrita devem produzir mensagem diagnóstica e saída diferente de zero.
Falhas de validação devem ser detectadas antes de escrever o CSV.

## Invariantes

- Toda data tem exatamente dois plantões contíguos e sem sobreposição.
- Em cada data trabalha uma única dupla, com cada turma em um turno.
- Duplas alternam em datas consecutivas, inclusive na virada do ano.
- Mantida a orientação na próxima escala da turma, o descanso é de 36 horas.
  Na passagem noturno → diurno ele é de 24 horas; na passagem inversa, de 48.
- Com ciclos de 14 dias, cada bloco de 28 dias dá a cada turma sete diurnos
  e sete noturnos, com dois sábados e dois domingos.

## Critérios de aceite

- Com a configuração de exemplo, o CSV de 2027 tem 730 linhas de plantão,
  começa em 01/01/2027 e termina em 31/12/2027, pelas datas de início.
- Em 01/01/2027, B faz o diurno e A faz o noturno. Em 09/01/2027, A faz
  o diurno e B faz o noturno. Em 10/01/2027, C faz o diurno e D faz o noturno.
- A diferença anual de plantões totais entre turmas é de no máximo um.
  Um ano bissexto tem 732 linhas de plantão.
- Com a mesma configuração, a geração produz o mesmo conteúdo.
- Validações e invariantes são respeitados.

## Restrições

Equações e método numérico só podem ser alterados com autorização. A
implementação se limita às funcionalidades especificadas. A escala mantém
quatro turmas, sem rendição adicional. Garantir 36 horas em todas as
transições exigiria mudar a cobertura ou a regra de revezamento. Os
intervalos de 24 horas exigem avaliação antes de adoção como regime 12x36.
