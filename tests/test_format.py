"""Size report formatting."""

from __future__ import annotations

from lupaxa.mysql_database_size.format import format_size_report, format_size_table


def test_format_size_table() -> None:
    rendered = format_size_table([("users", "10", "64B", "1.0 KiB")])
    assert "Table | Rows | Avg Row Length | Table Size" in rendered
    assert "users | 10   | 64B            | 1.0 KiB" in rendered


def test_format_size_report_includes_total() -> None:
    report = format_size_report("Table | Rows\n------+-----\nusers | 10", "1.0 KiB")
    assert report.endswith("Total Size: 1.0 KiB\n")
