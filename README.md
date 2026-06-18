# lol-pipeline

Pipeline de datos con temática de League of Legends construido sobre la API
pública de Riot Games (Data Dragon).

Proyecto de aprendizaje del stack moderno de Data Engineering:
Python · DuckDB · dbt · Airflow · Metabase

## Stack

| Fase          | Tecnología        | Qué hace                                      |
|---------------|-------------------|-----------------------------------------------|
| Extracción    | Python + requests | Conecta a la API y exporta datos a CSV        |
| Almacenamiento| DuckDB            | Carga y consulta los datos localmente         |
| Transformación| dbt               | Modelos SQL de limpieza y enriquecimiento     |
| Orquestación  | Airflow           | Automatiza el pipeline completo               |
| Visualización | Metabase          | Dashboards sobre los datos de campeones       |

## Uso

    # Extraer campeones (genera data/campeones.csv)
    python src/campeones.py

    # Cargar en DuckDB (genera data/lol.duckdb)
    python src/cargar_campeones.py
