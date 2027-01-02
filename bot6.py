import os
import asyncio
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ChatJoinRequestHandler,
    ContextTypes,
)

# --- CONFIG LOGGING ---
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logging.info("🚀 Démarrage du bot 2...")

# === CONFIGURATION ===
TOKEN6 = os.environ.get("TELEGRAM_TOKEN6")
CANAL_ID6_RAW = os.environ.get("CANAL_ID6")

missing_config = [
    name
    for name, value in (
        ("TELEGRAM_TOKEN6", TOKEN6),
        ("CANAL_ID6", CANAL_ID6_RAW),
    )
    if not value
]
if missing_config:
    logging.error("❌ Variables d'environnement manquantes : %s", ", ".join(missing_config))
    raise SystemExit(1)

try:
    CANAL_ID6 = int(CANAL_ID6_RAW)
except ValueError:
    logging.error("❌ CANAL_ID6 doit être un identifiant numérique valide.")
    raise SystemExit(1)

if CANAL_ID6 == 0:
    logging.error("❌ CANAL_ID6 ne peut pas être égal à 0.")
    raise SystemExit(1)

async def show_main_menu(user_id, bot):
    keyboard = [[InlineKeyboardButton("Me parler 💬", url="https://t.me/sofiavlaoff")]]
    await bot.send_message(
        chat_id=user_id,
        text=(
            "Viens discuter avec moi pour découvrir mes vidéos privées et photos exclusives  (c'est PAYANT : Si t'es un gars capable d'assumer pour viser du concret... go😁)\n"
            "Je fais même des demandes perso 🤯🙊\n\n"
            "Come chat with me to check out my private videos and exclusive photos 🫢 (This costs money: If you're a guy who's willing to pay to get the real deal... go for it😁)\n"
            "I even take custom requests 🤯🙊"
        ),
        reply_markup=InlineKeyboardMarkup(keyboard),
    )
    logging.info("Message principal envoyé à %s", user_id)

# --- /start ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    logging.info("/start reçu de %s", user_id)
    await show_main_menu(user_id, context.bot)

# --- Demande de rejoindre le canal ---
async def on_join_request(update: Update, context: ContextTypes.DEFAULT_TYPE):
    join_request = update.chat_join_request
    logging.info(
        "Requête pour rejoindre le canal reçue de %s",
        join_request.from_user.id,
    )
    await context.bot.approve_chat_join_request(
        chat_id=CANAL_ID6,
        user_id=join_request.from_user.id,
    )
    logging.info("Demande acceptée pour %s", join_request.from_user.id)
    await show_main_menu(join_request.user_chat_id, context.bot)


# === CONFIGURATION DU BOT ===
app_bot = ApplicationBuilder().token(TOKEN6).build()

app_bot.add_handler(CommandHandler("start", start))
app_bot.add_handler(ChatJoinRequestHandler(on_join_request))

# === LANCEMENT DU BOT (polling) ===
if __name__ == "__main__":
    logging.info("🚀 Lancement du bot2 en mode POLLING (Render Background Worker)")
    # Python 3.14 ne crée plus de boucle d'événements automatiquement
    asyncio.set_event_loop(asyncio.new_event_loop())
    app_bot.run_polling(
        allowed_updates=Update.ALL_TYPES,
        drop_pending_updates=False,
    )
