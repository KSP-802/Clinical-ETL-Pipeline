# Clinical ETL Pipeline

    **Last updated:** 2025-10-31

    ## Overview
    End-to-end extract/transform/load with a simple Airflow-style DAG and SQL load.

    ## Tech Stack
    - Python
- R
- SQL

    ## Repo Structure
    ```text
    clinical-etl-pipeline/
    ├── data/
    ├── notebooks/
    ├── src/
    ├── outputs/
    └── README.md
    ```

    ## Quickstart
    Python: `python src/etl.py`
R: `Rscript src/etl.R`
SQL: run `sql/create_tables.sql` then `sql/load_example.sql` in PostgreSQL/SQLite.

    ## Example Datasets
    - Located in `data/` with small synthetic samples you can replace with your own.

    ## Notes
    - These examples are simplified to run quickly.
    - Add unit tests and CI as you expand.
