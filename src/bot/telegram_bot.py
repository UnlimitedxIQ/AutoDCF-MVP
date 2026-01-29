import asyncio
import logging
import re
from typing import List
from telegram import InputFile, Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
from services.competitor_finder import CompetitorFinder
from services.template_filler import TemplateFiller
from utils.config import Settings


def _format_reply(prefix: str, tickers: List[str]) -> str:
    return prefix + "\n".join(tickers)

def _format_ticker(raw: str, fmt: str) -> str:
    value = raw.strip().upper()
    if not value:
        return value
    if ":" in value:
        return value
    try:
        return fmt.format(ticker=value)
    except Exception:
        return value


def _build_summary(settings: Settings, ticker: str, competitors: List[str]) -> str:
    formatted_ticker = _format_ticker(ticker, settings.template.ticker_format)
    formatted_competitors = [
        _format_ticker(c, settings.template.competitor_format) for c in competitors
    ]
    return (
        "Summary:\n"
        f"Ticker: {formatted_ticker}\n"
        f"Competitors: {', '.join(formatted_competitors)}"
    )

def _safe_filename(raw: str) -> str:
    cleaned = re.sub(r"[^A-Z0-9._-]", "_", raw.strip().upper())
    return cleaned or "OUTPUT"

def _ensure_event_loop() -> None:
    try:
        asyncio.get_event_loop()
    except RuntimeError:
        asyncio.set_event_loop(asyncio.new_event_loop())


async def _handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.message
    if message is None or message.text is None:
        return

    ticker = message.text.strip().upper()
    if not ticker:
        await message.reply_text("Send a stock ticker like AAPL.")
        return

    settings: Settings = context.application.bot_data["settings"]
    finder: CompetitorFinder = context.application.bot_data["finder"]
    filler: TemplateFiller = context.application.bot_data["filler"]

    try:
        competitors = await asyncio.to_thread(finder.find_competitors, ticker)
    except Exception:
        logging.exception("Competitor lookup failed")
        await message.reply_text("Could not generate competitors. Try again.")
        return

    await message.reply_text(_format_reply(settings.reply_prefix, competitors))

    try:
        output_path = await asyncio.to_thread(filler.create_workbook, ticker, competitors)
    except Exception:
        logging.exception("Template generation failed")
        await message.reply_text("Failed to create DCF file. Try again.")
        return

    summary = _build_summary(settings, ticker, competitors)
    download_name = f"{_safe_filename(ticker)}_DCF.BSAutomation{output_path.suffix}"
    with open(output_path, "rb") as f:
        doc = InputFile(f, filename=download_name)
        await message.reply_document(document=doc, caption=summary)


def run_bot(settings: Settings) -> None:
    if not settings.telegram_bot_token:
        raise ValueError("TELEGRAM_BOT_TOKEN is required.")

    application = ApplicationBuilder().token(settings.telegram_bot_token).build()
    application.bot_data["settings"] = settings
    application.bot_data["finder"] = CompetitorFinder(settings)
    application.bot_data["filler"] = TemplateFiller(settings)

    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, _handle_message))
    _ensure_event_loop()
    application.run_polling()
