#!/usr/bin/env python3
"""
📿 Azkar Telegram Bot
Sends Azkar Sabah, Azkar Masa, Azkar Sleep, Surat Al Mulk,
a daily Quran wird reminder, and a Friday Surat Al-Kahf reminder
(Algeria Time). Supports multiple groups.
"""

import asyncio
import logging
import os
from datetime import time

import pytz
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

asyncio.set_event_loop(asyncio.new_event_loop())

# ══════════════════════════════════════════════════════════
#  ⚙️  CONFIGURATION — Edit this section
# ══════════════════════════════════════════════════════════

BOT_TOKEN = os.getenv("BOT_TOKEN", "8814858795:AAERW4I4I28508NKmWs8u0Ts-Gntk2_NntE")

# ── Add all your group Chat IDs here ──────────────────────
GROUP_IDS = [
     "-1003581771261" , # Group 1 — replace with real ID
    "8076957537", # Group 2 — add more as needed
]

# ══════════════════════════════════════════════════════════

ALGERIA_TZ  = pytz.timezone("Africa/Algiers")
BASE_DIR    = os.path.dirname(__file__)

SABAH_IMAGE = os.path.join(BASE_DIR, "azkar_sabah.jpg")
MASA_IMAGE  = os.path.join(BASE_DIR, "azkar_masa.jpg")
MULK_IMAGE  = os.path.join(BASE_DIR, "surat_mulk.jpg")
SLEEP_IMAGE = os.path.join(BASE_DIR, "azkar_sleep.jpg")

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

MULK_CAPTION = (
    "📖 *سورة الملك*\n\n"
    "مَن قرأ سورة الملك كل ليلة منعه الله من عذاب القبر 🤲\n\n"
    "لا تنسَ قراءتها قبل النوم 🌙"
)

SLEEP_CAPTION = (
    "🌙 *أذكار النوم*\n\n"
    "قبل أن تنام، لا تنسَ أذكار النوم فهي حصنك بإذن الله\n\n"
    "نوم هنيء وقلب مطمئن 📿"
)

QURAN_WIRD_TEXT = (
    "السلام عليكم ورحمة الله وبركاته 🤍\n\n"
    "تذكيرٌ لطيف بورد القرآن اليوم. لا تدعنَّ انشغالات الدنيا تحرمكن من دقائق مع كلام الله، "
    "فخير ما نملأ به يومنا هو القرآن.\n\n"
    "قال ﷺ: «أحب الأعمال إلى الله أدومها وإن قل».\n\n"
    "حتى لو كان وردكِ قليلًا، فاحرصي على المداومة، فكل حرف تقرئينه لكِ به حسنة، "
    "والحسنة بعشر أمثالها🌸"
)

KAHF_CAPTION = (
    "🌟 *تذكير يوم الجمعة*\n\n"
    "لا تنسوا قراءة سورة الكهف اليوم، ففيها نور لكم بين الجمعتين بإذن الله 🤍\n\n"
    "جمعة مباركة 📖"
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


# ── Helpers: send to ALL groups ──────────────────────────────────────────────

async def broadcast(context: ContextTypes.DEFAULT_TYPE, image_path: str, caption: str, label: str) -> None:
    """Send an image to every group in GROUP_IDS."""
    logger.info(f"📤 Broadcasting {label} to {len(GROUP_IDS)} group(s) …")
    with open(image_path, "rb") as photo_file:
        photo_bytes = photo_file.read()

    for chat_id in GROUP_IDS:
        try:
            await context.bot.send_photo(
                chat_id=chat_id,
                photo=photo_bytes,
                caption=caption,
                parse_mode="Markdown",
            )
            logger.info(f"   ✅ Sent {label} → {chat_id}")
        except Exception as e:
            logger.error(f"   ❌ Failed to send {label} → {chat_id}: {e}")


async def broadcast_text(context: ContextTypes.DEFAULT_TYPE, text: str, label: str) -> None:
    """Send a plain text message to every group in GROUP_IDS."""
    logger.info(f"📤 Broadcasting {label} to {len(GROUP_IDS)} group(s) …")
    for chat_id in GROUP_IDS:
        try:
            await context.bot.send_message(
                chat_id=chat_id,
                text=text,
                parse_mode="Markdown",
            )
            logger.info(f"   ✅ Sent {label} → {chat_id}")
        except Exception as e:
            logger.error(f"   ❌ Failed to send {label} → {chat_id}: {e}")


# ── Scheduled jobs ────────────────────────────────────────────────────────────

async def send_azkar_sabah(context: ContextTypes.DEFAULT_TYPE) -> None:
    await broadcast(context, SABAH_IMAGE, SABAH_CAPTION, "Azkar Sabah")

async def send_azkar_masa(context: ContextTypes.DEFAULT_TYPE) -> None:
    await broadcast(context, MASA_IMAGE, MASA_CAPTION, "Azkar Masa")

async def send_surat_mulk(context: ContextTypes.DEFAULT_TYPE) -> None:
    await broadcast(context, MULK_IMAGE, MULK_CAPTION, "Surat Al Mulk")

async def send_azkar_sleep(context: ContextTypes.DEFAULT_TYPE) -> None:
    await broadcast(context, SLEEP_IMAGE, SLEEP_CAPTION, "Azkar Sleep")

async def send_quran_wird(context: ContextTypes.DEFAULT_TYPE) -> None:
    await broadcast_text(context, QURAN_WIRD_TEXT, "Quran Wird Reminder")

async def send_kahf_reminder(context: ContextTypes.DEFAULT_TYPE) -> None:
    await broadcast_text(context, KAHF_CAPTION, "Surat Al-Kahf Friday Reminder")


# ── Manual commands ───────────────────────────────────────────────────────────

async def cmd_start(update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "📿 *بوت الأذكار اليومية*\n\n"
        "🌅 أذكار الصباح   ← *05:00 صباحاً*\n"
        "🌙 أذكار المساء   ← *05:30 مساءً*\n"
        "😴 أذكار النوم    ← *10:15 مساءً*\n"
        "📖 سورة الملك     ← *10:00 ليلاً*\n"
        "📿 تذكير ورد القرآن ← *01:30 ظهراً*\n"
        "🌟 سورة الكهف (الجمعة) ← *11:00 صباحاً*\n\n"
        f"📡 عدد المجموعات: *{len(GROUP_IDS)}*\n"
        "التوقيت: الجزائر 🇩🇿",
        parse_mode="Markdown",
    )

async def cmd_sabah(update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Admin: /sabah — send morning azkar now"""
    await send_azkar_sabah(context)

async def cmd_masa(update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Admin: /masa — send evening azkar now"""
    await send_azkar_masa(context)

async def cmd_mulk(update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Admin: /mulk — send Surat Al Mulk now"""
    await send_surat_mulk(context)

async def cmd_sleep(update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Admin: /sleep — send sleep azkar now"""
    await send_azkar_sleep(context)

async def cmd_wird(update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Admin: /wird — send Quran wird reminder now"""
    await send_quran_wird(context)

async def cmd_kahf(update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Admin: /kahf — send Surat Al-Kahf reminder now"""
    await send_kahf_reminder(context)


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        logger.error("Please set BOT_TOKEN!")
        return
    if not GROUP_IDS or GROUP_IDS[0] == "-1001111111111":
        logger.error("Please set your GROUP_IDS in the config section!")
        return

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # ── Daily schedules (Algeria Time = UTC+1) ──────────────────
    app.job_queue.run_daily(
        send_azkar_sabah,
        time=time(hour=5, minute=0, tzinfo=ALGERIA_TZ),
        name="azkar_sabah_daily",
    )
    app.job_queue.run_daily(
        send_azkar_masa,
        time=time(hour=17, minute=30, tzinfo=ALGERIA_TZ),
        name="azkar_masa_daily",
    )
    app.job_queue.run_daily(
        send_surat_mulk,
        time=time(hour=22, minute=0, tzinfo=ALGERIA_TZ),
        name="surat_mulk_daily",
    )
    app.job_queue.run_daily(
        send_azkar_sleep,
        time=time(hour=22, minute=15, tzinfo=ALGERIA_TZ),
        name="azkar_sleep_daily",
    )
    app.job_queue.run_daily(
        send_quran_wird,
        time=time(hour=13, minute=30, tzinfo=ALGERIA_TZ),
        name="quran_wird_daily",
    )
    # Friday only — days: Mon=0 ... Sun=6, so Friday = 4
    app.job_queue.run_daily(
        send_kahf_reminder,
        time=time(hour=11, minute=0, tzinfo=ALGERIA_TZ),
        days=(4,),
        name="kahf_friday",
    )

    # ── Commands ────────────────────────────────────────────────
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("sabah", cmd_sabah))
    app.add_handler(CommandHandler("masa",  cmd_masa))
    app.add_handler(CommandHandler("mulk",  cmd_mulk))
    app.add_handler(CommandHandler("sleep", cmd_sleep))
    app.add_handler(CommandHandler("wird",  cmd_wird))
    app.add_handler(CommandHandler("kahf",  cmd_kahf))

    logger.info("🤖 Azkar Bot is running …")
    logger.info("   🌅 Azkar Sabah        → 05:00 AM Algeria Time")
    logger.info("   🌙 Azkar Masa         → 05:30 PM Algeria Time")
    logger.info("   📖 Surat Al Mulk      → 10:00 PM Algeria Time")
    logger.info("   😴 Azkar Sleep        → 10:15 PM Algeria Time")
    logger.info("   📿 Quran Wird Reminder→ 01:30 PM Algeria Time")
    logger.info("   🌟 Surat Al-Kahf      → 11:00 AM (Fridays) Algeria Time")
    logger.info("   📡 Groups             → %d group(s)", len(GROUP_IDS))

    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
