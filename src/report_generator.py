def generate_report(ticker: str, metrics: dict) -> str:
    total_return = metrics["total_return"]
    volatility = metrics["annual_volatility"]
    max_drawdown = metrics["max_drawdown"]

    if total_return > 0.05:
        trend_text = "the stock has shown a positive trend over the selected period"
    elif total_return < -0.05:
        trend_text = "the stock has shown a negative trend over the selected period"
    else:
        trend_text = "the stock has moved sideways over the selected period"

    if volatility > 0.35:
        risk_text = "annualized volatility is relatively high, which suggests larger price swings"
    elif volatility > 0.2:
        risk_text = "annualized volatility is moderate, so risk should still be monitored"
    else:
        risk_text = "annualized volatility is relatively low compared with more volatile equities"

    drawdown_text = (
        f"the maximum drawdown was {max_drawdown:.2%}, "
        "which measures the largest decline from a recent peak"
    )

    return (
        f"For {ticker.upper()}, {trend_text}. "
        f"The latest close is {metrics['latest_close']}. "
        f"The total return is {total_return:.2%}, and {risk_text}. "
        f"During this period, {drawdown_text}. "
        "This report is for learning and analysis only and is not investment advice."
    )
