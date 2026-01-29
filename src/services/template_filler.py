from pathlib import Path
import re
from typing import List
from openpyxl import load_workbook
from openpyxl.utils.exceptions import InvalidFileException
from utils.config import Settings
from utils.paths import project_root


class TemplateFiller:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.root = project_root()

    def create_workbook(self, ticker: str, competitors: List[str]) -> Path:
        template_path = Path(self.settings.template.path)
        if not template_path.is_absolute():
            template_path = self.root / template_path
        if not template_path.exists():
            raise FileNotFoundError(f"Template not found: {template_path}")
        output_dir = Path(self.settings.template.output_dir)
        if not output_dir.is_absolute():
            output_dir = self.root / output_dir
        output_dir.mkdir(parents=True, exist_ok=True)

        # Keep VBA macros for Capital IQ queries to work
        keep_vba = True
        try:
            wb = load_workbook(template_path, keep_vba=keep_vba)
        except InvalidFileException as exc:
            raise ValueError(
                "Template must be .xlsx or .xlsm. Excel .xlsb files are not supported."
            ) from exc
        ws = wb.active
        if self.settings.template.sheet_name:
            ws = wb[self.settings.template.sheet_name]

        if self.settings.template.ticker_cell:
            ws[self.settings.template.ticker_cell] = self._format_ticker(
                ticker, self.settings.template.ticker_format
            )

        for idx, cell in enumerate(self.settings.template.competitor_cells):
            if idx < len(competitors):
                ws[cell] = self._format_ticker(
                    competitors[idx], self.settings.template.competitor_format
                )
            else:
                ws[cell] = ""

        output_ext = ".xlsm"
        safe_ticker = self._safe_filename(ticker)
        output_path = output_dir / f"{safe_ticker}_DCF.BSAutomation{output_ext}"
        wb.save(output_path)
        return output_path

    def _format_ticker(self, raw: str, fmt: str) -> str:
        value = raw.strip().upper()
        if not value:
            return value
        if ":" in value:
            return value
        try:
            return fmt.format(ticker=value)
        except Exception:
            return value

    def _safe_filename(self, raw: str) -> str:
        cleaned = re.sub(r"[^A-Z0-9._-]", "_", raw.strip().upper())
        return cleaned or "output"
