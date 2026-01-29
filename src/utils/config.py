import os
from dataclasses import dataclass
from typing import List
import yaml
from dotenv import load_dotenv
from utils.paths import project_root


@dataclass
class TemplateSettings:
    path: str
    output_dir: str
    sheet_name: str
    ticker_cell: str
    competitor_cells: List[str]
    ticker_format: str
    competitor_format: str


@dataclass
class Settings:
    openai_model: str
    reply_prefix: str
    template: TemplateSettings
    prompt: str
    openai_api_key: str
    telegram_bot_token: str
    log_level: str


def load_env() -> None:
    env_path = project_root() / ".env"
    load_dotenv(dotenv_path=env_path, override=True)


def load_settings() -> Settings:
    root = project_root()
    settings_path = root / "config" / "settings.yaml"
    prompt_path = root / "config" / "prompt.txt"

    with open(settings_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}

    prompt = prompt_path.read_text(encoding="utf-8").strip()

    openai_model = (data.get("openai") or {}).get("model", "gpt-4o-mini")
    reply_prefix = (data.get("telegram") or {}).get(
        "reply_prefix",
        "Creating DCF Model\nCompetitors Chosen:\n",
    )

    template_data = data.get("template") or {}
    template = TemplateSettings(
        path=template_data.get("path", "templates/dcf_template.xlsm"),
        output_dir=template_data.get("output_dir", "output"),
        sheet_name=template_data.get("sheet_name", ""),
        ticker_cell=template_data.get("ticker_cell", ""),
        competitor_cells=template_data.get("competitor_cells", []),
        ticker_format=template_data.get("ticker_format", "{ticker}"),
        competitor_format=template_data.get("competitor_format", "{ticker}"),
    )

    return Settings(
        openai_model=openai_model,
        reply_prefix=reply_prefix,
        template=template,
        prompt=prompt,
        openai_api_key=os.getenv("OPENAI_API_KEY", ""),
        telegram_bot_token=os.getenv("TELEGRAM_BOT_TOKEN", "")
        or os.getenv("TELEGRAM_API", ""),
        log_level=os.getenv("LOG_LEVEL", "INFO"),
    )
