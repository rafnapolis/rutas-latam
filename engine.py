import json
from typing import List, Dict

def cargar_rutas(ruta_archivo: str = "data/rutas_demo.json") -> List[Dict]:
    with open(ruta_archivo, "r", encoding="utf-8") as f:
        return json.load(f)

def buscar_y_calcular(origen: str, destino: str, adultos: int = 1) -> Dict[str, List[Dict]]:
    rutas = cargar_rutas()
    micros = []
    vuelos = []

    for r in rutas:
        if r["origen"].lower() == origen.lower() and r["destino"].lower() == destino.lower():
            item = r.copy()
            item["adultos"] = adultos
            item["precio_total"] = round(r["precio_unitario"] * adultos, 2)
            if r["tipo"] == "micro":
                micros.append(item)
            elif r["tipo"] == "vuelo":
                vuelos.append(item)

    micros.sort(key=lambda x: x["precio_total"])
    vuelos.sort(key=lambda x: x["precio_total"])
    return {"micros": micros, "vuelos": vuelos}
