import requests
import csv
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("API_KEY")

url = "https://ddragon.leagueoflegends.com/cdn/14.1.1/data/es_ES/champion.json"

respuesta = requests.get(url)
datos = respuesta.json()

with open("data/campeones.csv", "w", newline="", encoding="utf-8") as fichero:
    escritor = csv.writer(fichero)
    escritor.writerow([
        "id", "key", "nombre", "titulo", "descripcion",
        "tag1", "tag2", "recurso",
        "info_ataque", "info_defensa", "info_magia", "info_dificultad",
        "hp", "hp_por_nivel", "mp", "mp_por_nivel",
        "velocidad_movimiento", "armadura", "armadura_por_nivel",
        "resistencia_magica", "rm_por_nivel", "rango_ataque",
        "regen_hp", "regen_hp_por_nivel", "regen_mp", "regen_mp_por_nivel",
        "critico", "critico_por_nivel",
        "dano_ataque", "dano_ataque_por_nivel",
        "velocidad_ataque_por_nivel", "velocidad_ataque"
    ])

    for clave, valor in datos["data"].items():
        tags = valor["tags"]
        info = valor["info"]
        stats = valor["stats"]

        escritor.writerow([
            valor["id"],
            valor["key"],
            valor["name"],
            valor["title"],
            valor["blurb"],
            tags[0] if len(tags) > 0 else "",
            tags[1] if len(tags) > 1 else "",
            valor["partype"],
            info["attack"], info["defense"], info["magic"], info["difficulty"],
            stats["hp"], stats["hpperlevel"],
            stats["mp"], stats["mpperlevel"],
            stats["movespeed"],
            stats["armor"], stats["armorperlevel"],
            stats["spellblock"], stats["spellblockperlevel"],
            stats["attackrange"],
            stats["hpregen"], stats["hpregenperlevel"],
            stats["mpregen"], stats["mpregenperlevel"],
            stats["crit"], stats["critperlevel"],
            stats["attackdamage"], stats["attackdamageperlevel"],
            stats["attackspeedperlevel"], stats["attackspeed"]
        ])

print(f"CSV generado: {len(datos['data'])} campeones, 32 columnas")
