import requests
from datetime import datetime

from core.config import settings


LEVEL_EMOJI = {
    "DEBUG": "🐛",
    "INFO": "ℹ️",
    "WARNING": "⚠️",
    "ERROR": "🚨",
    "CRITICAL": "🔥",
}


def bale_sink(message):
    """
    Loguru custom sink that sends logs to Bale Bot via HTTP
    """
    record = message.record

    level_name = record["level"].name
    emoji = LEVEL_EMOJI.get(level_name, "📌")

    text = (
        f"{emoji} *Application Log*\n\n"
        f"*Level:* {level_name}\n"
        f"*Time:* {record['time'].strftime('%Y-%m-%d %H:%M:%S')}\n"
        f"*Location:* {record['name']}:{record['line']}\n\n"
        f"*Message:*\n{record['message']}"
    )

    payload = {
        "chat_id": settings.BALE_CHAT_ID,
        "text": text,
        "parse_mode": "Markdown",
    }

    try:
        requests.post(
            f"https://tapi.bale.ai/bot{settings.BALE_BOT_TOKEN}/sendMessage",
            json=payload,
            timeout=3,
        )
    except Exception as exc:
        # ❗ NEVER log with Loguru inside a sink
        # ❗ Just fail silently or print
        print("Bale sink failed:", exc)
