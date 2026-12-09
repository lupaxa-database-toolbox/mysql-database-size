"""Text formatting for size reports."""

from __future__ import annotations

from collections.abc import Sequence

_SIZE_HEADERS = ("Table", "Rows", "Avg Row Length", "Table Size")


def format_text_table(headers: tuple[str, ...], rows: Sequence[tuple[str, ...]]) -> str:
    """Format rows as a fixed-width pipe-separated text table."""
    widths = [len(h) for h in headers]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(cell))
    separator = "-+-".join("-" * width for width in widths)

    def format_row(cells: tuple[str, ...]) -> str:
        return " | ".join(cell.ljust(widths[index]) for index, cell in enumerate(cells))

    lines = [format_row(headers), separator]
    lines.extend(format_row(row) for row in rows)
    return "\n".join(lines)


def format_size_table(rows: list[tuple[str, str, str, str]]) -> str:
    """Format table size rows as a text table."""
    return format_text_table(_SIZE_HEADERS, rows)


def format_size_report(table_text: str, total_size: str) -> str:
    """Format the table output and total size line."""
    return f"{table_text}\n\nTotal Size: {total_size}\n"
