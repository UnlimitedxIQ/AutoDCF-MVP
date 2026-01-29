import json
import re
from typing import List
from clients.openai_client import OpenAIClient
from utils.config import Settings


class CompetitorFinder:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.client = OpenAIClient(settings.openai_api_key)

    def find_competitors(self, ticker: str) -> List[str]:
        content = self.client.get_competitors(
            ticker=ticker,
            system_prompt=self.settings.prompt,
            model=self.settings.openai_model,
        )
        tickers = self._parse_tickers(content)
        if len(tickers) != 5:
            raise ValueError(f"Expected 5 tickers, got {len(tickers)}: {tickers}")
        return tickers

    def _parse_tickers(self, content: str) -> List[str]:
        try:
            data = json.loads(content)
            if isinstance(data, list):
                return [str(x).strip().upper() for x in data if str(x).strip()]
        except json.JSONDecodeError:
            pass

        tokens = re.findall(r"[A-Z]{1,5}", content.upper())
        deduped = []
        for t in tokens:
            if t not in deduped:
                deduped.append(t)
        return deduped[:5]
