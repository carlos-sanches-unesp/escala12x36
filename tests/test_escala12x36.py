import csv
from datetime import date

import pytest

from src import escala12x36


def test_carregar_config_rejeita_ciclo_zero(tmp_path):
    config = tmp_path / "escala.toml"
    config.write_text(
        'data_referencia_inicial = "2026/12/26"\n'
        "dias_ciclo_inversao = 0\n"
        "ano_geracao_escala = 2027\n"
        'arquivo_saida = "results/escala.csv"\n',
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="dias_ciclo_inversao"):
        escala12x36.load_config(config)


def test_gerar_csv_usa_datas_brasileiras_e_inverte_turnos(tmp_path, monkeypatch):
    # A raiz temporária protege o CSV gerado pelo comando make run.
    monkeypatch.setattr(escala12x36, "__file__", str(tmp_path / "src/escala12x36.py"))

    escala12x36.write_schedule(date(2026, 12, 26), 14, 2027)

    with (tmp_path / "results/escala.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        assert next(reader) == ["data", "turno", "turma"]
        rows = list(reader)

    assert len(rows) == 730
    assert rows[:2] == [["01/01/2027", "diurno", "B"], ["01/01/2027", "noturno", "A"]]
    assert rows[16:18] == [
        ["09/01/2027", "diurno", "A"],
        ["09/01/2027", "noturno", "B"],
    ]
    assert rows[-1][:2] == ["31/12/2027", "noturno"]
