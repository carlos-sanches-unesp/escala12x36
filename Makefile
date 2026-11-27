CONFIG ?= config/example.toml

.PHONY: run test lint format format-check check

run:
	.venv/bin/python src/escala12x36.py --config "$(CONFIG)"

test:
	@status=0; .venv/bin/pytest || status=$$?; \
	if [ "$$status" -eq 5 ]; then \
		echo "Nenhum teste coletado."; \
	else \
		exit "$$status"; \
	fi

lint:
	.venv/bin/ruff check .

format:
	.venv/bin/ruff format .

format-check:
	.venv/bin/ruff format --check .

check: lint format-check test
