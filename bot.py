import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters

TOKEN = "8586161351:AAHT9lmVQo363GyQ1gLVPZstFpN-Cp8Vssk"

async def start(update: Update, context):
    await update.message.reply_text(
        "Olá! Envie um link de TikTok, Shopee, Instagram, Kwai, Facebook ou YouTube para baixar."
    )

async def baixar(update: Update, context):
    url = update.message.text.strip()

    # ---------- TIKTOK ----------
    if "tiktok.com" in url:
        try:
            api = f"https://api.tikdown.org/api/download?url={url}"
            r = requests.get(api).json()
            video_url = r["video"]
            await update.message.reply_video(video_url)
        except:
            await update.message.reply_text("Erro ao baixar do TikTok.")
        return

    # ---------- SHOPEE ----------
    if "shopee" in url:
        try:
            api = "https://shopeevideo.app/api/download"
            req = requests.post(api, json={"url": url}).json()
            video = req["video_url"]
            await update.message.reply_video(video)
        except:
            await update.message.reply_text("Erro ao baixar da Shopee.")
        return

    # ---------- INSTAGRAM ----------
    if "instagram.com" in url or "ig.me" in url:
        try:
            api = "https://saveig.app/api/ajaxSearch"
            data = {"q": url}
            r = requests.post(api, data=data).json()
            video_url = r["medias"][0]["url"]
            await update.message.reply_video(video_url)
        except:
            await update.message.reply_text("Erro ao baixar do Instagram.")
        return

    # ---------- KWAI ----------
    if "kwai" in url:
        try:
            api = f"https://www.kwai-video-downloader.com/media-info/?url={url}"
            r = requests.get(api).json()
            video_url = r["data"]["video"]
            await update.message.reply_video(video_url)
        except:
            await update.message.reply_text("Erro ao baixar do Kwai.")
        return

    # ---------- FACEBOOK ----------
    if "facebook.com" in url or "fb.watch" in url:
        try:
            api = "https://fdownloader.net/api/ajaxSearch"
            r = requests.post(api, data={"q": url}).json()
            video_url = r["links"][0]["url"]
            await update.message.reply_video(video_url)
        except:
            await update.message.reply_text("Erro ao baixar do Facebook.")
        return

    # ---------- YOUTUBE ----------
    if "youtu.be" in url or ("youtube.com" in url and "shorts" in url):
        try:
            api = "https://ytshorts.savetube.me/api/ajaxSearch"
            r = requests.post(api, data={"q": url}).json()
            video = r["medias"][0]["url"]
            await update.message.reply_video(video)
        except:
            await update.message.reply_text("Erro ao baixar do YouTube.")
        return

    # ---------- LINK INVÁLIDO ----------
    await update.message.reply_text(
        "Envie um link válido de TikTok, Shopee, Instagram, Kwai, Facebook ou YouTube."
    )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, baixar))

app.run_polling()