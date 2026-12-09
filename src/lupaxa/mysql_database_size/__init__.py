"""Report MySQL table sizes.

The PyPI distribution name is ``lupaxa-mysql-database-size``. Import this package
as ``lupaxa.mysql_database_size``.
"""

from __future__ import annotations

from lupaxa.mysql_database_size.calculator import DatabaseSizeCalculator
from lupaxa.mysql_database_size.format import format_size_report, format_size_table, format_text_table
from lupaxa.mysql_database_size.sql import quote_identifier, quote_like_pattern
from lupaxa.mysql_database_size.version import __version__, get_version

__all__ = [
    "DatabaseSizeCalculator",
    "__version__",
    "format_size_report",
    "format_size_table",
    "format_text_table",
    "get_version",
    "quote_identifier",
    "quote_like_pattern",
]
