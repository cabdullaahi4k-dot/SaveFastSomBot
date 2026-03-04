import os
import yt_dlp
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# --- HALKAAN GELI TOKEN-KAAGA ---
TOKEN = "8251812832:AAHspBt_bl8nkHUDXUDHl9f1zLnv4ISkxpU"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Ku soo dhawaaw! Ii soo dir link-ga muuqaalka (TikTok ama YouTube).")

async def download_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    await update.message.reply_text("Hadda shaqada ayaa socota... sug xoogaa ⏳")
    
    file_path = "video.mp4"
    ydl_opts = {'format': 'best', 'outtmpl': file_path, 'quiet': True}

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        await update.message.reply_video(video=open(file_path, 'rb'), caption="Waa kan muuqaalkaagii!")
        os.remove(file_path)
    except Exception as e:
        await update.message.reply_text(f"Khalad ayaa dhacay. Hubi link-ga.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_video))
    print("Bot-kii wuu kacay!")
    app.run_polling()

if __name__ == '__main__':
    main()