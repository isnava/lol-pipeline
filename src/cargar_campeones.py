import duckdb

# Conectar a la base de datos (la crea si no existe)
con = duckdb.connect("data/lol.duckdb")

# Leer el CSV y cargarlo como tabla
con.execute("""
    CREATE OR REPLACE TABLE campeones AS
    SELECT * FROM read_csv_auto('data/campeones.csv')
""")

# Verificar que se cargó bien
resultado = con.execute("SELECT COUNT(*) FROM campeones").fetchall()
for fila in resultado:
    print(fila)

con.close()