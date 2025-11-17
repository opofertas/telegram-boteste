import os
import time
import threading
import telebot
from flask import Flask


# ===============================
# CONFIGURAÇÕES DO BOT
# ===============================
BOT_TOKEN = os.getenv("BOT_TOKEN", "8560880538:AAGjtWDWz-nXRLqFAfTQsfME31NqNAEVemA")
CHAT_ID = os.getenv("CHAT_ID", "1003269524862")
INTERVALO_SEGUNDOS = 20 # tempo entre cupons


bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(__name__)


# ===============================
# FUNÇÃO QUE ENVIA CUPONS SEM PARAR
# ===============================
def enviar_cupons():
while True:
try:
cupom = "🔥 CUPOM AUTOMÁTICO GERADO 🔥\nUse: DESCONTO10"
bot.send_message(CHAT_ID, cupom)
time.sleep(INTERVALO_SEGUNDOS)
except Exception as e:
print(f"Erro ao enviar cupom: {e}")
time.sleep(5)


# Thread paralela para não travar o Flask
threading.Thread(target=enviar_cupons, daemon=True).start()




# ===============================
# ROTA BÁSICA PARA TESTAR SE O SERVIDOR ESTÁ ONLINE
# ===============================
@app.route('/')
def home():
return "Bot de cupons está rodando!"




# ===============================
# INICIAR FLASK (Render usa porta dinâmica)
# ===============================
if __name__ == "__main__":
port = int(os.getenv("PORT", 5000))
app.run(host="0.0.0.0", port=port)
