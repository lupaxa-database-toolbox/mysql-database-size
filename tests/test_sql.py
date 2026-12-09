"""MySQL identifier quoting."""

from __future__ import annotations

from lupaxa.mysql_database_size.sql import quote_identifier, quote_like_pattern


def test_quote_simple_identifier() -> None:
    assert quote_identifier("mydb") == "`mydb`"


def test_quote_like_pattern_escapes_wildcards() -> None:
    assert quote_like_pattern("100%_off") == "100\\%\\_off"
