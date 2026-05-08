import os

from dotenv import load_dotenv
from openai import OpenAI


def generate_ai_report(ticker: str, metrics: dict) -> str:
    """
    Generate a short financial analysis report using the OpenAI API.
    Set OPENAI_API_KEY in your environment or in a local .env file.
    """
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return (
            "AI report is not available because OPENAI_API_KEY is not set. "
            "You can still use the dashboard for quantitative analysis."
        )

    client = OpenAI()
    model = os.getenv("OPENAI_MODEL", "gpt-5.2")
    prompt = f"""
You are a financial data analyst. Please write a concise analysis report
based on the following stock metrics.

Ticker: {ticker}
Latest Close: {metrics.get("latest_close")}
Total Return: {metrics.get("total_return")}
Annual Volatility: {metrics.get("annual_volatility")}
Max Drawdown: {metrics.get("max_drawdown")}

Please include:
1. Trend summary
2. Risk observation
3. Possible interpretation
4. Disclaimer that this is not investment advice
"""

    response = client.responses.create(
        model=model,
        input=prompt,
    )
    return response.output_text
