from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8362080522:AAE5UxVDdnVmr39zTEsnv8Oi4SVoyUqqBME"

# Remplace par ton ID Telegram personnel ou chat_id du canal privé
ADMIN_ID = 5647701748  

# Ensemble pour suivre qui a déjà envoyé sa candidature
candidats = set()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "Bonjour et merci pour votre intérêt ! Pour envoyer votre candidature, merci de suivre ce modèle :\n\n"
        "- Prénom/nom\n"
        "- Âge (18 ans minimum)\n"
        "- Photo de la CNI accompagnée d’un papier sur lequel est inscrit \"anomaly\", seule l’adresse peut être cachée et tout autre document est refusé.\n"
        "- Motivations\n"
        "- Compétences\n"
        "- Vous reconnaissez avoir lu et accepté les règles/informations dans le canal public.\n\n"
        "⚠️ Attention ⚠️\n"
        "Vous n’avez droit qu’à 1 seul message."
    )
    await update.message.reply_text(message)

async def recevoir_candidature(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user

    if user.id in candidats:
        await update.message.reply_text("Vous avez déjà envoyé une candidature !")
        return

    candidats.add(user.id)

    # Message de confirmation à l'utilisateur
    await update.message.reply_text(
        "Candidature envoyée ✅\n\nMerci pour votre confiance ! "
        "Si votre profil est retenu, une réponse vous sera envoyée dès que possible."
    )

    # Prépare le message pour toi / canal
    candidature = (
        f"📥 Nouvelle candidature reçue :\n"
        f"👤 Nom : {user.first_name}\n"
        f"🔗 Username : @{user.username if user.username else 'Aucun'}\n"
        f"🆔 ID : {user.id}\n\n"
        f"📝 Message :\n{update.message.text}"
    )

    await context.bot.send_message(chat_id=ADMIN_ID, text=candidature)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, recevoir_candidature))
    print("Bot lancé... Appuyez sur Ctrl+C pour arrêter")
    app.run_polling()

if __name__ == "__main__":
    main()
