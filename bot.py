
import os
import urllib.parse
import urllib.request

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

messaggio = "✅ Pocket Signal Pro è collegato correttamente!"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

dati = urllib.parse.urlencode({
    "chat_id": CHAT_ID,
    "text": messaggio
}).encode()

richiesta = urllib.request.Request(url, data=dati)

with urllib.request.urlopen(richiesta, timeout=20) as risposta:
    print(risposta.read().decode())
