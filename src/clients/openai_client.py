from openai import OpenAI


class OpenAIClient:
    def __init__(self, api_key: str) -> None:
        if not api_key:
            raise ValueError("OPENAI_API_KEY is required.")
        self.client = OpenAI(api_key=api_key)

    def get_competitors(self, ticker: str, system_prompt: str, model: str) -> str:
        response = self.client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Ticker: {ticker}"},
            ],
            temperature=0.2,
        )
        return response.choices[0].message.content.strip()
