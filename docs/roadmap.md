# lol-pipeline — Roadmap

Pipeline de datos con temática de League of Legends construido sobre la API de
Riot Games (Data Dragon). El objetivo es aprender el stack moderno de Data
Engineering end-to-end.

## Fases

### Fase 1 — Extracción
**Tecnología:** Python + requests
**Qué se construye:** conexión a la API Data Dragon, extracción de datos de
campeones, exportar a CSV

### Fase 2 — Almacenamiento
**Tecnología:** DuckDB
**Qué se construye:** carga del CSV en base de datos local, consultas básicas
de exploración

### Fase 3 — Transformación
**Tecnología:** dbt
**Qué se construye:** modelos SQL sobre DuckDB (limpieza, tipos,
enriquecimiento de datos)

### Fase 4 — Orquestación
**Tecnología:** Airflow
**Qué se construye:** DAGs que automatizan el pipeline completo
(extracción → carga → transformación)

### Fase 5 — Visualización
**Tecnología:** Metabase
**Qué se construye:** dashboards conectados a DuckDB para explorar los datos
de campeones
