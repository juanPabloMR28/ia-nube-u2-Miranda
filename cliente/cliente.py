# servidor/main.py --- Microservicio de IA (servidor) ---
import requests
BASE = "http://localhost:8000" # al desplegar, cambia por la URL publica

salud = requests.get(f"{BASE}/health", timeout=10) # 1) esta vivo?
print("Salud:", salud.status_code, salud.json())

flor = {"largo_sepalo": 6.7, "ancho_sepalo": 3.1, # 2) datos (contrato)
        "largo_petalo": 4.7, "ancho_petalo": 1.5}
resp = requests.post(f"{BASE}/predict", json=flor, timeout=10) # 3) predice

if resp.status_code == 200: # 4) interpreta
    d = resp.json()
    print(f"Prediccion: {d['clase']} (confianza {d['confianza']})")
else:
    print("Error:", resp.status_code, resp.text)