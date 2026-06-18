# Reestructuración del proyecto lol-pipeline — Plan de implementación

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Reorganizar el repositorio en carpetas `src/`, `docs/`, `data/`, depurar `CLAUDE.md` y escribir documentación de fases.

**Architecture:** Reorganización estructural pura — no hay nueva lógica de negocio. Los scripts existentes se mueven a `src/`, los archivos generados a `data/` (gitignoreada), la documentación a `docs/`. Los paths internos se actualizan. Todos los scripts se ejecutan desde la raíz del proyecto.

**Tech Stack:** Python 3.14, DuckDB 1.5.4, Git, uv

## Global Constraints

- Los scripts siempre se ejecutan desde la raíz: `python src/<script>.py`
- `data/` no se versiona en git
- No se añade nueva lógica a los scripts — solo cambios de path y movimientos de archivo

---

### Task 1: Mover scripts a `src/` y corregir paths

**Files:**
- Crear: `src/` (carpeta)
- Mover: `campeones.py` → `src/campeones.py`
- Mover: `cargar_campeones.py` → `src/cargar_campeones.py`

**Interfaces:**
- Produces: `src/campeones.py` escribe en `data/campeones.csv`; `src/cargar_campeones.py` lee `data/campeones.csv` y escribe `data/lol.duckdb`

- [ ] **Step 1: Crear carpeta `src/` y mover scripts con git mv**

```bash
mkdir src
git mv campeones.py src/campeones.py
git mv cargar_campeones.py src/cargar_campeones.py
```

- [ ] **Step 2: Corregir path de escritura en `src/campeones.py` (línea 14)**

Cambiar:
```python
with open("campeones.csv", "w", newline="", encoding="utf-8") as fichero:
```
por:
```python
with open("data/campeones.csv", "w", newline="", encoding="utf-8") as fichero:
```

- [ ] **Step 3: Corregir paths en `src/cargar_campeones.py`**

Línea 4, cambiar:
```python
con = duckdb.connect("lol.duckdb")
```
por:
```python
con = duckdb.connect("data/lol.duckdb")
```

Línea 9, cambiar:
```python
    SELECT * FROM read_csv_auto('campeones.csv')
```
por:
```python
    SELECT * FROM read_csv_auto('data/campeones.csv')
```

- [ ] **Step 4: Crear carpeta `data/` (necesaria antes de verificar)**

```bash
mkdir data
```

- [ ] **Step 5: Verificar que `src/campeones.py` corre sin errores**

```bash
python src/campeones.py
```
Salida esperada: `CSV generado: 166 campeones, 32 columnas`
Archivo creado: `data/campeones.csv`

- [ ] **Step 6: Verificar que `src/cargar_campeones.py` corre sin errores**

```bash
python src/cargar_campeones.py
```
Salida esperada: `(166,)`
Archivo creado: `data/lol.duckdb`

- [ ] **Step 7: Commit**

```bash
git add src/campeones.py src/cargar_campeones.py
git commit -m "refactor: mover scripts a src/ y actualizar paths a data/"
```

---

### Task 2: Actualizar `.gitignore` y mover archivos generados

**Files:**
- Modify: `.gitignore`
- Eliminar del tracking: `campeones.csv`, `lol.duckdb` (ya movidos a `data/` en Task 1)

**Interfaces:**
- Consumes: carpeta `data/` creada en Task 1

- [ ] **Step 1: Eliminar archivos generados que quedaron en la raíz**

`campeones.csv` está trackeado por git (estaba en el primer commit); usar `git rm`.
`lol.duckdb` es un archivo no trackeado; borrarlo directamente.

```bash
git rm campeones.csv
rm lol.duckdb
```

- [ ] **Step 2: Actualizar `.gitignore`**

El archivo actualmente solo tiene `.env`. Añadir al final:
```
data/
__pycache__/
.venv/
```

- [ ] **Step 3: Verificar que git no rastrea `data/`**

```bash
git status
```
`data/` no debe aparecer. Solo `campeones.csv` (deleted) y `.gitignore` en los cambios.

- [ ] **Step 4: Commit**

```bash
git add .gitignore
git commit -m "chore: limpiar archivos generados de la raiz y actualizar .gitignore"
```

---

### Task 3: Eliminar artefactos de práctica

**Files:**
- Delete: `prueba.py`
- Delete: `main.py`

- [ ] **Step 1: Eliminar con git rm**

```bash
git rm prueba.py main.py
```

- [ ] **Step 2: Verificar**

```bash
git status
```
Esperado: `deleted: main.py` y `deleted: prueba.py` en staged changes.

- [ ] **Step 3: Commit**

```bash
git commit -m "chore: eliminar artefactos de practica (prueba.py, main.py)"
```

---

### Task 4: Escribir documentación de fases

**Files:**
- Crear: `docs/roadmap.md`
- Crear: `docs/estado_actual.md`

**Interfaces:**
- Produces: `docs/estado_actual.md` será referenciado desde `CLAUDE.md` en Task 5

- [ ] **Step 1: Crear `docs/roadmap.md` con el siguiente contenido**

```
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
```

- [ ] **Step 2: Crear `docs/estado_actual.md` con el siguiente contenido**

```
## Estado actual

**Fase:** 2 — Almacenamiento (DuckDB)

**Hecho:**
- Extracción de 166 campeones desde Data Dragon API (Fase 1 completa)
- CSV con 32 columnas generado en data/campeones.csv
- Tabla `campeones` cargada en data/lol.duckdb
- Estructura de carpetas reorganizada (src/, docs/, data/)

**Próximo paso:**
- Explorar la tabla con DuckDB desde Python (consultas básicas sobre campeones)
```

- [ ] **Step 3: Commit**

```bash
git add docs/roadmap.md docs/estado_actual.md
git commit -m "docs: añadir roadmap y estado actual del proyecto"
```

---

### Task 5: Reescribir `CLAUDE.md` y `README.md`

**Files:**
- Modify: `CLAUDE.md`
- Modify: `README.md`

**Interfaces:**
- Consumes: `docs/estado_actual.md` (referenciado en CLAUDE.md)

- [ ] **Step 1: Reemplazar el contenido completo de `CLAUDE.md` con lo siguiente**

```
# CLAUDE.md — lol-pipeline

## Quién soy
Ismael, Data Engineer con 4 años de experiencia en Informatica PowerCenter,
SQL (Teradata, SQL Server, Oracle), ETL y orquestación con Control-M.
Sin experiencia previa en stack moderno de datos ni en visualización.

## El proyecto
Pipeline de datos de League of Legends (API Data Dragon) construido para
aprender el stack moderno de Data Engineering y demostrar esa transición
en entrevistas.

## Stack y estructura
Stack objetivo: Python → DuckDB → dbt → Airflow → Metabase

    lol-pipeline/
    ├── src/          ← scripts Python
    ├── docs/         ← roadmap y estado actual
    ├── data/         ← archivos generados (no versionados)
    └── pyproject.toml

## Estado actual
Ver docs/estado_actual.md

## Cómo enseñarme
- **Nunca dar código sin explicar primero qué hace y por qué**
- **Guiar con pistas hacia la solución, no dar la respuesta directamente**
- **Tratar cada concepto como si fuera nuevo para mí**
- Aprendo mejor con práctica inmediata sobre algo concreto, no con teoría pura
- Tengo buen instinto para cuestionar código que no entiendo en lugar de
  copiarlo a ciegas
```

- [ ] **Step 2: Reemplazar el contenido completo de `README.md` con lo siguiente**

```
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
```

- [ ] **Step 3: Commit**

```bash
git add CLAUDE.md README.md
git commit -m "docs: reescribir CLAUDE.md y README.md"
```
