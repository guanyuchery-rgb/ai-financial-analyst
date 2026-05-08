# AI Financial Analyst

A lightweight financial data analysis dashboard built with Python, Streamlit, Pandas, Matplotlib and OpenAI API.

## Project Positioning

AI Financial Analyst is a Python-based financial data analysis tool that supports stock ticker input, automatically fetches market data, calculates return, volatility, maximum drawdown and moving average indicators, displays charts with Streamlit, and can later use AI to generate analysis reports.

## Project Background

This project aims to simulate a junior financial analyst workflow. Users can input a stock ticker, fetch historical price data, calculate key risk-return metrics, visualize price trends, and generate an AI-assisted analysis report.

## Features

- Fetch historical stock price data
- Calculate daily return, cumulative return, annual volatility and maximum drawdown
- Plot price trend with moving averages
- Plot cumulative return
- Generate AI-assisted financial analysis report
- Interactive dashboard built with Streamlit

## Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit
- yfinance
- OpenAI API

## Metrics

- Daily Return: day-over-day percentage change in close price
- Cumulative Return: compounded return over the selected period
- Annualized Volatility: daily return standard deviation annualized with 252 trading days
- Maximum Drawdown: largest peak-to-trough decline over the selected period
- Moving Average: rolling average of close price for trend observation

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

Optional AI report setup:

```bash
export OPENAI_API_KEY="your_api_key_here"
```

You can also override the model:

```bash
export OPENAI_MODEL="gpt-5.2"
```

## Future Improvements

- Add benchmark comparison
- Add Sharpe ratio
- Add portfolio analysis
- Add financial statement analysis
- Add RAG-based financial report reading

## Interview Pitch

I built an AI Financial Analyst project that simulates a financial data analyst workflow. After the user enters a stock ticker, the system automatically fetches historical market data, calculates cumulative return, annualized volatility, maximum drawdown and moving averages. It then uses Streamlit to display price trends and return curves, and integrates the OpenAI API to generate a concise analysis report. This project demonstrates my ability to combine Python data analysis, financial metric calculation, visualization and AI tooling.
