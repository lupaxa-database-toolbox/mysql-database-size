<p align="center">
  <a href="https://github.com/lupaxa-database-toolbox">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/database-toolbox/readme-logo.png" alt="Database Toolbox" />
  </a>
</p>

<h1 align="center">MySQL Database Size</h1>

MySQL Database Size prints a per-table size report for one database. Each row shows the table name, row count, average row length, and table size. Sizes come from MySQL's table statistics and are printed with binary units.

A total follows the table.

The PyPI name is `lupaxa-mysql-database-size`. The import path is `lupaxa.mysql_database_size`. The console script is `mysql-database-size`.

## Install

```bash
pip install lupaxa-mysql-database-size
```

Requires Python 3.11 or newer.

## Examples

Print sizes for every base table in `shop`. `--port` defaults to `3306`.

```bash
mysql-database-size \
  --username app \
  --password secret \
  --hostname db.example.com \
  --database shop
```

Write the same report to a file:

```bash
mysql-database-size \
  --username app \
  --password secret \
  --hostname db.example.com \
  --port 3306 \
  --database shop \
  --output sizes.txt
```

A report looks like this:

```text
Table     | Rows | Avg Row Length | Table Size
----------+------+----------------+-----------
customers | 1200 | 128 Bytes      | 1.5 MiB
orders    | 8400 | 256 Bytes      | 12.0 MiB

Total Size: 13.5 MiB
```

The account needs permission to read table status for that database. Views are left out. Only base tables are listed.

<a href="https://github.com/the-lupaxa-project">
  <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
