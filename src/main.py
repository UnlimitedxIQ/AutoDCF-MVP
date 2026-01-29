from utils.config import load_env, load_settings
from utils.logging import setup_logging
from bot.telegram_bot import run_bot


def main() -> None:
    load_env()
    settings = load_settings()
    setup_logging(settings)
    run_bot(settings)


if __name__ == "__main__":
    main()
