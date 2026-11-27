# escala12x36

Projeto em Python para estudar uma escala contínua de vigilância 24 horas.
As duplas A/B e C/D alternam os dias. Em cada dupla, uma turma faz o diurno
(06:00–18:00) e a outra faz o noturno (18:00–06:00). A orientação se inverte
a cada 14 dias na configuração de exemplo. A rotação aproxima a jornada
12x36 e produz descansos de 24 ou 48 horas nas transições.

O modelo, o formato do CSV e os critérios de aceite estão em [SPEC.md](SPEC.md).

## Estrutura

- `SPEC.md` define o modelo e a saída.
- `AGENTS.md` registra as regras de desenvolvimento.
- `config/example.toml` contém uma configuração de referência.
- `pyproject.toml` declara Python e as ferramentas de desenvolvimento.
- `Makefile` centraliza os comandos.
- `.gitignore` exclui o ambiente local, os caches e os resultados gerados.
- `src/escala12x36.py` implementa a geração do CSV.

## Ambiente e instalação

Com Python 3.11 ou superior e Make, execute na raiz do projeto:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
```

## Configuração

O Makefile usa `config/example.toml` por padrão. O exemplo gera o ano de
2027 a partir da âncora `2026/12/26`, com inversões a cada 14 dias e saída em
`results/escala.csv`, com datas no formato `DD/MM/AAAA`. Para selecionar outro TOML, use
`make run CONFIG=caminho/para/config.toml`.

## Comandos

| Comando | Ação |
|---|---|
| `make run` | Gera o CSV. |
| `make test` | Executa o pytest quando houver testes. |
| `make lint` | Analisa o código Python com Ruff. |
| `make format` | Formata o código Python com Ruff. |
| `make format-check` | Verifica a formatação com Ruff. |
| `make check` | Executa lint, verificação de formatação e testes. |
