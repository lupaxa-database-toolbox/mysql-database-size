"""Calculate MySQL table sizes."""

from __future__ import annotations

import sys
from typing import Any, cast

import mysql.connector
from humanize import naturalsize
from mysql.connector import errorcode
from mysql.connector.connection import MySQLConnection
from mysql.connector.cursor import MySQLCursorDict

from lupaxa.mysql_database_size.format import format_size_report, format_size_table
from lupaxa.mysql_database_size.sql import quote_identifier, quote_like_pattern


class DatabaseSizeCalculator:
    """Report row counts and on-disk sizes for database tables."""

    def __init__(
        self,
        *,
        username: str,
        password: str,
        database: str,
        hostname: str,
        port: int = 3306,
        output: str | None = None,
    ) -> None:
        self.credentials = {
            "username": username,
            "password": password,
            "database": database,
            "hostname": hostname,
            "port": port,
        }
        self.output = output
        self.dbh: MySQLConnection | None = None
        self.cursor: MySQLCursorDict | None = None

    def connect_to_database(self) -> None:
        """Open a connection to the MySQL database."""
        try:
            self.dbh = cast(
                MySQLConnection,
                mysql.connector.connect(
                    host=str(self.credentials["hostname"]),
                    user=str(self.credentials["username"]),
                    password=str(self.credentials["password"]),
                    database=str(self.credentials["database"]),
                    port=int(cast(int | str, self.credentials["port"])),
                ),
            )
            self.cursor = cast(MySQLCursorDict, self.dbh.cursor(dictionary=True))
        except mysql.connector.Error as err:
            if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
                print("Something is wrong with your user name or password")
            elif err.errno == errorcode.ER_BAD_DB_ERROR:
                print("Database does not exist")
            else:
                print(err)
            sys.exit(1)

    def get_tables(self) -> list[str]:
        """Return base tables in the database."""
        assert self.cursor is not None
        database_name = str(self.credentials["database"])
        database = quote_identifier(database_name)
        self.cursor.execute(f"SHOW FULL TABLES FROM {database} WHERE Table_type = 'BASE TABLE'")
        key = f"Tables_in_{database_name}"
        return [str(cast(dict[str, Any], table)[key]) for table in self.cursor.fetchall()]

    def build_size_rows(self, tables: list[str]) -> tuple[list[tuple[str, str, str, str]], int]:
        """Build formatted size rows and the total byte size."""
        assert self.cursor is not None
        database = quote_identifier(str(self.credentials["database"]))
        rows: list[tuple[str, str, str, str]] = []
        total_size = 0
        for table_name in tables:
            like_pattern = quote_like_pattern(table_name)
            self.cursor.execute(f"SHOW TABLE STATUS FROM {database} LIKE '{like_pattern}'")
            for raw_row in self.cursor.fetchall():
                row = cast(dict[str, Any], raw_row)
                data_length = int(row["Data_length"] or 0)
                index_length = int(row["Index_length"] or 0)
                table_size = data_length + index_length
                total_size += table_size
                rows.append(
                    (
                        str(row["Name"]),
                        str(row["Rows"]),
                        naturalsize(int(row["Avg_row_length"] or 0), binary=True),
                        naturalsize(table_size, binary=True),
                    )
                )
        return rows, total_size

    def render_size_details(self) -> str:
        """Connect, gather sizes, and return the report text."""
        self.connect_to_database()
        tables = self.get_tables()
        size_rows, total_size = self.build_size_rows(tables)
        table_text = format_size_table(size_rows)
        return format_size_report(table_text, naturalsize(total_size, binary=True))

    def display_size_details(self) -> None:
        """Print or write the table size details."""
        report = self.render_size_details()
        if self.output:
            with open(self.output, "w", encoding="utf-8") as outfile:
                outfile.write(report)
        else:
            print(report, end="")

    def close_connection(self) -> None:
        """Close the database connection."""
        if self.cursor:
            self.cursor.close()
        if self.dbh:
            self.dbh.close()
