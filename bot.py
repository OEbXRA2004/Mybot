#!/usr/bin/env python3
"""
📿 Azkar Telegram Bot
Sends Azkar Sabah & Azkar Masa daily to a Telegram group (Algeria Time)
"""
import asyncio
import logging
import os
from datetime import time

asyncio.set_event_loop(asyncio.new_event_loop())

import pytz
from telegram import Bot
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# ─────────────────────────────────────────────
#  ⚙️  CONFIGURATION  — edit these two lines
# ─────────────────────────────────────────────
BOT_TOKEN = os.getenv("BOT_TOKEN", "8814858795:AAERW4I4I28508NKmWs8u0Ts-Gntk2_NntE")
CHAT_ID   = os.getenv("CHAT_ID",   "-1003581771261")   # e.g. -1001234567890
# ─────────────────────────────────────────────

ALGERIA_TZ   = pytz.timezone("Africa/Algiers")
SABAH_IMAGE  = os.path.join(os.path.dirname(__file__), "azkar_sabah.jpg")
MASA_IMAGE   = os.path.join(os.path.dirname(__file__), "azkar_masa.jpg")

SABAH_CAPTION = (
    "🌅 *أذكار الصباح*\n\n"
    "اللهم بك أصبحنا وبك أمسينا وبك نحيا وبك نموت وإليك النشور\n\n"
    "لا تنسَ أن تقرأ أذكار الصباح 📿"
)

MASA_CAPTION = (
    "🌙 *أذكار المساء*\n\n"
    "اللهم بك أمسينا وبك أصبحنا وبك نحيا وبك نموت وإليك المصير\n\n"
    "لا تنسَ أن تقرأ أذكار المساء 📿"
)

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(message)s",
    level=logging.INFO,
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("azkar_bot.log", encoding="utf-8"),
    ],
)
logger = logging.getLogger(__name__)


# ── Scheduled jobs ────────────────────────────────────────────────────────────

async def send_azkar_sabah(context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends morning azkar image to the group."""
    logger.info("📤 Sending Azkar Sabah …")
    try:
        with open(SABAH_IMAGE, "rb") as photo:
            await context.bot.send_photo(
                chat_id=CHAT_ID,
                photo=photo,
                caption=SABAH_CAPTION,
                parse_mode="Markdown",
            )
        logger.info("✅ Azkar Sabah sent successfully.")
    except Exception as e:
        logger.error(f"❌ Failed to send Azkar Sabah: {e}")


async def send_azkar_masa(context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends evening azkar image to the group."""
    logger.info("📤 Sending Azkar Masa …")
    try:
        with open(MASA_IMAGE, "rb") as photo:
            await context.bot.send_photo(
                chat_id=CHAT_ID,
                photo=photo,
                caption=MASA_CAPTION,
                parse_mode="Markdown",
            )
        logger.info("✅ Azkar Masa sent successfully.")
    except Exception as e:
        logger.error(f"❌ Failed to send Azkar Masa: {e}")


# ── Manual commands (optional) ────────────────────────────────────────────────

async def cmd_sabah(update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Admin command: /sabah — send morning azkar immediately."""
    await send_azkar_sabah(context)


async def cmd_masa(update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Admin command: /masa — send evening azkar immediately."""
    await send_azkar_masa(context)


async def cmd_start(update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "📿 *بوت الأذكار اليومية*\n\n"
        "🌅 أذكار الصباح تُرسل كل يوم الساعة *5:00 صباحاً*\n"
        "🌙 أذكار المساء تُرسل كل يوم الساعة *5:30 مساءً*\n\n"
        "التوقيت: الجزائر 🇩🇿",
        parse_mode="Markdown",
    )


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        logger.error("Please set BOT_TOKEN in config or as environment variable!")
        return
    if CHAT_ID == "YOUR_GROUP_CHAT_ID_HERE":
        logger.error("Please set CHAT_ID in config or as environment variable!")
        return

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # ── Daily schedules (Algeria Time = UTC+1) ──
    app.job_queue.run_daily(
        send_azkar_sabah,
        time=time(hour=5, minute=0, second=0, tzinfo=ALGERIA_TZ),
        name="azkar_sabah_daily",
    )
    app.job_queue.run_daily(
        send_azkar_masa,
        time=time(hour=17, minute=30, second=0, tzinfo=ALGERIA_TZ),
        name="azkar_masa_daily",
    )

    # ── Admin commands ──
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("sabah", cmd_sabah))
    app.add_handler(CommandHandler("masa",  cmd_masa))

    logger.info("🤖 Azkar Bot is running …")
    logger.info("   🌅 Azkar Sabah  → 05:00 AM Algeria Time")
    logger.info("   🌙 Azkar Masa   → 05:30 PM Algeria Time")
    logger.info("   📌 Group Chat ID: %s", CHAT_ID)

    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
