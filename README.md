# AI Financial Analyst

A Python + Streamlit MVP for interactive stock analysis.

## Goal

Users enter a stock ticker and time range. The app fetches historical price data, calculates return, volatility, maximum drawdown and moving averages, then displays charts and a concise analysis report.

## Features

- Fetch historical stock prices with yfinance
- Clean and transform data with pandas
- Calculate daily return, cumulative return, annualized volatility, maximum drawdown and moving averages
- Visualize price trend, cumulative return and drawdown with matplotlib
- Run as an interactive Streamlit app
- Generate a short rule-based analysis report

## Project Structure

```text
ai-financial-analyst/
├── app.py
├── streamlit_app.py
├── requirements.txt
├── src/
    ├── data_loader.py
    ├── indicators.py
│   ├── report_generator.py
│   └── charts.py
├── data/
└── README.md
```

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

For Streamlit Community Cloud, use either `app.py` or `streamlit_app.py` as the main file path.

## Metrics

- Daily Return: percentage change from the previous close
- Cumulative Return: compounded return over the selected period
- Annualized Volatility: daily return standard deviation multiplied by sqrt(252)
- Maximum Drawdown: largest decline from a previous high
- Moving Average: rolling average of close price
