"""MySQL identifier quoting."""

from __future__ import annotations


def quote_identifier(name: str) -> str:
    """Return a backtick-quoted MySQL identifier."""
    escaped = name.replace("`", "``")
    return f"`{escaped}`"


def quote_like_pattern(table_name: str) -> str:
    """Escape a table name for use in a SHOW TABLE STATUS ... LIKE clause."""
    return table_name.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_").replace("'", "''")
