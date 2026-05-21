"""
Entry point – khởi động Telegram Bot.
"""

import asyncio
import logging
import sys

from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    CallbackQueryHandler, filters,
)

from config import config
from bot.handlers import (
    cmd_start, cmd_help, cmd_analyze, cmd_recommend,
    handle_text, handle_callback,
)
from cache.cache_manager import create_cache_manager

# ══════════════════════════════════════════════════════════════════════
# LOGGING
# ══════════════════════════════════════════════════════════════════════

logging.basicConfig(
    format="%(asctime)s │ %(levelname)-8s │ %(name)s │ %(message)s",
    level=logging.INFO,
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("bot.log", encoding="utf-8"),
    ],
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("telegram").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)


# ══════════════════════════════════════════════════════════════════════
# BACKGROUND TASKS
# ══════════════════════════════════════════════════════════════════════

async def _cache_cleanup_task(cache, interval: int = 300):
    """Dọn dẹp cache hết hạn mỗi 5 phút."""
    while True:
        await asyncio.sleep(interval)
        try:
            n = await cache.clear_expired()
            if n > 0:
                logger.info(f"Cache cleanup: xóa {n} entries hết hạn")
        except Exception as e:
            logger.error(f"Cache cleanup lỗi: {e}")


# ══════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════

def main():
    if not config.TELEGRAM_TOKEN:
        logger.error("❌ TELEGRAM_TOKEN chưa được cấu hình!")
        sys.exit(1)

    logger.info("🚀 Khởi động Crypto Futures Analyzer Bot...")
    logger.info(f"   Cache backend: {config.CACHE_BACKEND}")
    logger.info(f"   API key mode:  {'ON' if config.USE_API_KEY else 'OFF'}")

    # ── Khởi tạo cache ────────────────────────────────────────────
    cache = create_cache_manager(config)

    # ── Tạo Application ───────────────────────────────────────────
    app = (
        Application.builder()
        .token(config.TELEGRAM_TOKEN)
        .concurrent_updates(True)
        .build()
    )

    # ── Đăng ký handlers ──────────────────────────────────────────
    app.add_handler(CommandHandler("start",     cmd_start))
    app.add_handler(CommandHandler("help",      cmd_help))
    app.add_handler(CommandHandler("analyze",   cmd_analyze))
    app.add_handler(CommandHandler("recommend", cmd_recommend))
    app.add_handler(CallbackQueryHandler(handle_callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    # ── Background task dọn cache ─────────────────────────────────
    async def _post_init(application):
        asyncio.create_task(_cache_cleanup_task(cache))
        logger.info("✅ Bot đã sẵn sàng!")

    app.post_init = _post_init

    # ── Chạy ──────────────────────────────────────────────────────
    logger.info("📡 Polling started...")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()