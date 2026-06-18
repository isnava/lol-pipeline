# Diseño: Estructura del proyecto lol-pipeline

**Fecha:** 2026-06-18  
**Autor:** Ismael  

---

## Contexto

El proyecto lol-pipeline está en su fase inicial. Existe código funcional (extracción de campeones desde la API Data Dragon y carga en DuckDB), pero sin estructura de carpetas, documentación de fases ni un CLAUDE.md depurado. El objetivo es reorganizar el repo para que sea legible como portfolio y útil como referencia de aprendizaje.

---

## Estructura de carpetas

```
lol-pipeline/
├── src/
│   ├── campeones.py
│   └── cargar_campeones.py
├── docs/
│   ├── roadmap.md
│   └── estado_actual.md
├── data/                   ← en .gitignore (archivos generados)
│   ├── campeones.csv
│   └── lol.duckdb
├── README.md
├── CLAUDE.md
├── .gitignore
└── pyproject.toml
```

**Archivos a eliminar:**
- `prueba.py` — artefacto de práctica, sin función
- `main.py` — placeholder vacío, sin función

---

## Archivos a crear o modificar

### `docs/roadmap.md`
Documento estable. Define las 5 fases del proyecto con nombre, tecnología principal y qué se construye en cada una. Sin checkboxes ni estado de progreso.

Fases:
1. **Extracción** — Python + requests: conexión a API Data Dragon, exportar datos a CSV
2. **Almacenamiento** — DuckDB: cargar CSV en base de datos local
3. **Transformación** — dbt: modelos SQL sobre DuckDB (limpieza, enriquecimiento)
4. **Orquestación** — Airflow: DAGs para automatizar el pipeline completo
5. **Visualización** — Metabase: dashboards conectados a DuckDB

### `docs/estado_actual.md`
Documento dinámico. Se actualiza al final de cada sesión. Contiene:
- Fase actual
- Qué está hecho (bullets simples)
- Próximo paso concreto

### `CLAUDE.md` (reescrito)
Solo lo que guía el comportamiento de Claude:
- Quién es el usuario (perfil técnico para calibrar explicaciones)
- Stack y estructura de carpetas (contexto mínimo de orientación)
- Cómo enseñar (reglas de colaboración — sección más importante)
- Puntero a `docs/estado_actual.md` para el estado actual

Sin historial de sesiones, sin contexto estratégico personal, sin fechas estimadas.

### `README.md`
Un párrafo describiendo el proyecto y el stack. Función: portfolio visible en GitHub.

### `.gitignore` (actualizado)
Añadir: `data/`, `__pycache__/`, `.venv/` (si no están ya).

### `src/cargar_campeones.py` (fix de path)
Actualizar referencia `'campeones.csv'` → `'data/campeones.csv'` para que no se rompa al mover el archivo.

---

## Qué NO cambia

- El código de `campeones.py` y `cargar_campeones.py` (solo se mueven a `src/`)
- `pyproject.toml`
- `.env`
- La lógica de extracción y carga ya implementada

---

## Criterios de éxito

- Estructura de carpetas implementada y carpetas `src/`, `docs/`, `data/` creadas
- `roadmap.md` y `estado_actual.md` escritos y coherentes con el progreso real
- `CLAUDE.md` sin secciones de historial ni contexto estratégico personal
- `README.md` con descripción básica del proyecto
- `.gitignore` actualizado; `data/` no se versiona
- `cargar_campeones.py` funciona con el nuevo path
- `prueba.py` y `main.py` eliminados
