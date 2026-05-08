import streamlit as st

from src.ai_report import generate_ai_report
from src.charts import plot_cumulative_return, plot_price_with_ma
from src.data_loader import load_price_data
from src.metrics import add_return_features, calculate_summary_metrics


st.set_page_config(page_title="AI Financial Analyst", layout="wide")

st.title("AI Financial Analyst")
st.caption("A lightweight financial data analysis dashboard built with Python.")

ticker = st.sidebar.text_input("Stock Ticker", value="AAPL")
period = st.sidebar.selectbox(
    "Period",
    options=["3mo", "6mo", "1y", "2y", "5y"],
    index=2,
)

if st.sidebar.button("Run Analysis", type="primary"):
    try:
        df = load_price_data(ticker, period)
        df = add_return_features(df)
        metrics = calculate_summary_metrics(df)

        st.subheader(f"Analysis Result: {ticker.upper()}")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Latest Close", metrics["latest_close"])
        col2.metric("Total Return", f"{metrics['total_return']:.2%}")
        col3.metric("Annual Volatility", f"{metrics['annual_volatility']:.2%}")
        col4.metric("Max Drawdown", f"{metrics['max_drawdown']:.2%}")

        st.divider()
        st.subheader("Price Trend")
        st.pyplot(plot_price_with_ma(df), clear_figure=True)

        st.subheader("Cumulative Return")
        st.pyplot(plot_cumulative_return(df), clear_figure=True)

        st.subheader("AI Generated Report")
        with st.spinner("Generating report..."):
            report = generate_ai_report(ticker.upper(), metrics)
        st.write(report)

        with st.expander("Show Raw Data"):
            st.dataframe(df.tail(100), use_container_width=True)
    except Exception as exc:
        st.error(f"Error: {exc}")
else:
    st.info("Enter a ticker and click 'Run Analysis'.")
