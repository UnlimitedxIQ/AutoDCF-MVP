AutoDCF MVP

This project listens to a Telegram bot for a stock ticker, uses gpt-4o-mini to find 5 competitors, replies with the list, fills a DCF Excel template, and sends the file back.

Setup
1. Copy .env.example to .env and fill TELEGRAM_BOT_TOKEN and OPENAI_API_KEY.
2. Place your Excel template at templates/dcf_template.xlsm (or update config/settings.yaml).
3. Update the sheet name and cell addresses in config/settings.yaml.
4. If Excel blocks macros, open the file once and enable content, or use Windows file properties to unblock it.
5. If your template expects an exchange prefix, adjust template.ticker_format and template.competitor_format.

Run
pip install -r requirements.txt
python src/main.py

Architecture
- Entry: scripts/run_bot.ps1 -> src/main.py
- Config: .env + config/settings.yaml + config/prompt.txt
- Bot: src/bot/telegram_bot.py
- OpenAI client: src/clients/openai_client.py
- Services: src/services/competitor_finder.py + src/services/template_filler.py
- Outputs: output/ (generated workbooks)

Docs
- MCP setup guide: docs/MCP_SETUP_GUIDE.md
