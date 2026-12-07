# cliente/cliente.py --- consume la API (cliente) ---
import requests
BASE = "https://ia-nube-u2-miranda.onrender.com" # URL publica en Render (antes: http://localhost:8000)

salud = requests.get(f"{BASE}/health", timeout=60) # 1) esta vivo?
print("Salud:", salud.status_code, salud.json())

flor = {"largo_sepalo": 6.3, "ancho_sepalo": 3.3,
        "largo_petalo": 6.0, "ancho_petalo": 2.5}
resp = requests.post(f"{BASE}/predict", json=flor, timeout=60) # 3) predice

if resp.status_code == 200: # 4) interpreta
    d = resp.json()
    print(f"Prediccion: {d['clase']} (confianza {d['confianza']})")
else:
    print("Error:", resp.status_code, resp.text)