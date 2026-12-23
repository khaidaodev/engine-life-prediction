"""Tests for src/data_loading.py on a tiny made-up file, no download needed."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from data_loading import COLUMNS, SENSORS, read_table  # noqa: E402

ROW = " ".join(["1", "1", "-0.0007", "-0.0004", "100.0"] + ["1.5"] * 21) + "  "
TEXT = ROW + "\n" + ROW.replace("1 1 ", "1 2 ", 1) + "\n"


def test_26_named_columns():
    assert len(COLUMNS) == 26 and len(SENSORS) == 21


def test_read_table_names_and_types():
    table = read_table(TEXT)
    assert list(table.columns) == COLUMNS
    assert table["cycle"].tolist() == [1, 2]
    assert table["unit"].dtype.kind == "i"


def test_trailing_spaces_dont_add_columns():
    assert read_table(TEXT).shape == (2, 26)
