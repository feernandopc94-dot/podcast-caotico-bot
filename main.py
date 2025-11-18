import os
from flask import Flask, request
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")
WEBHOOK_URL = os.getenv("WEBHOOK_URL")

CHARACTERS = [
    "Lulo Barroso","Bolonaro Rachetti","Ciroc Gomeso","Morocho da Justiça",
    "Tebetina Silvério","Neymaro Júnior","Messulo Andrezzi","Cristiano Renaldo",
    "Titeiro Bacchi","Casemito","Tom Cruzo","The Rocão","Jonny Deppson",
    "Robert Downeiros","Will Sumite","Kanyesto Westone","Eminemo Slim",
    "Shakirona","Annitona","Justin Bieboso","Zé Coach","Mano Gamer Tóxico",
    "Tia Conspiraciona","O Espiritualista Quântico","Influencer Cringe"
]

THEMES = [
    "política","futebol","cinema","música","internet","fofoca","teoria maluca",
    "discussão aleatória","um acontecimento absurdo","futuro do planeta",
    "uma celebridade desconhecida","um meme viral"
]

def generate_episode():
    import random
    cast = random.sample(CHARACTERS, 3)
    theme = random.choice(THEMES)
    p1,p2,p3 = cast

    lines = []
    lines.append("🎙️ PODCAST CAÓTICO — EPISÓDIO ALEATÓRIO")
    lines.append(f"🎭 Tema: {theme.upper()}")
    lines.append(f"👥 Trio: {p1}, {p2}, {p3}")
    lines.append("")
    lines.append(f"{p1}: Eu queria começar dizendo que {theme} não é pra amadores.")
    lines.append(f"{p2}: Lá vem você com essa história de novo, {p1.split()[0]}.")
    lines.append(f"{p3}: Continua que eu tô adorando a briga.")
    lines.append("")
    lines.append(f"{p1}: VOCÊ NÃO ENTENDE NADA DE {theme}, MEU FILHO!")
    lines.append(f"{p2}: Você parou no tempo! Se atualiza, criatura.")
    lines.append(f"{p3}: O público vai amar esse caos.")
    lines.append("")
    lines.append("💥 Todos começam a gritar, a câmera treme e explode.")
    lines.append("🔚 Fim do episódio.")
    return "\n".join(lines)

app = Flask(__name__)
application = Application.builder().token(TOKEN).build()

async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🎙️ Bem-vindo ao Podcast Caótico! Use /episodio.")

async def episodio_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(generate_episode())

application.add_handler(CommandHandler("start", start_cmd))
application.add_handler(CommandHandler("episodio", episodio_cmd))

@app.post("/webhook")
async def webhook():
    data = request.get_json(force=True)
    update = Update.de_json(data, application.bot)
    await application.process_update(update)
    return "ok"

@app.get("/")
def home():
    return "Podcast Caótico Bot – ONLINE"

async def init_webhook():
    await application.bot.delete_webhook()
    await application.bot.set_webhook(f"{WEBHOOK_URL}/webhook")

import asyncio
asyncio.get_event_loop().run_until_complete(init_webhook())

if __name__ == "__main__":
    port=int(os.environ.get("PORT",10000))
    app.run(host="0.0.0.0", port=port)
