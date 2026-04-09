import requests
import os

def enviar_a_make(evento, data):
    url = os.getenv("MAKE_WEBHOOK_URL")

    if not url:
        print("⚠️ Webhook no configurado")
        return

    payload = {
        "evento": evento,
        "data": data
    }

    try:
        response = requests.post(url, json=payload)
        print(f"✅ Evento {evento} enviado:", response.status_code)
    except Exception as e:
        print("❌ Error:", e)