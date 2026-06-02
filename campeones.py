import requests
import csv
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("API_KEY")

url = "https://ddragon.leagueoflegends.com/cdn/14.1.1/data/es_ES/champion.json"

respuesta = requests.get(url)
datos = respuesta.json()

with open("campeones.csv", "w", newline="", encoding="utf-8") as fichero:
    escritor = csv.writer(fichero)
    escritor.writerow(["clave","valor"])
    for clave,valor in datos["data"].items():
        escritor.writerow([clave,valor["key"]])
    
print("Fichero creado correctamente")
