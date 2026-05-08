import streamlit as st


st.set_page_config(page_title="AI Financial Analyst", layout="wide")

st.title("AI Financial Analyst")
st.caption("A lightweight stock analysis MVP built with Python, pandas, matplotlib and Streamlit.")

ticker = st.sidebar.text_input("Stock Ticker", value="AAPL")
period = st.sidebar.selectbox(
    "Period",
    options=["3mo", "6mo", "1y", "2y", "5y"],
    index=2,
)

if st.sidebar.button("Run Analysis", type="primary"):
    try:
        from src.charts import plot_cumulative_return, plot_drawdown, plot_price_with_moving_averages
        from src.data_loader import load_price_data
        from src.indicators import add_indicators, calculate_summary_metrics
        from src.report_generator import generate_report

        df = load_price_data(ticker, period)
        df = add_indicators(df)
        metrics = calculate_summary_metrics(df)

        st.subheader(f"Analysis Result: {ticker.upper()}")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Latest Close", metrics["latest_close"])
        col2.metric("Total Return", f"{metrics['total_return']:.2%}")
        col3.metric("Annual Volatility", f"{metrics['annual_volatility']:.2%}")
        col4.metric("Max Drawdown", f"{metrics['max_drawdown']:.2%}")

        st.divider()
        st.subheader("Price Trend")
        st.pyplot(plot_price_with_moving_averages(df), clear_figure=True)

        chart_col1, chart_col2 = st.columns(2)
        with chart_col1:
            st.subheader("Cumulative Return")
            st.pyplot(plot_cumulative_return(df), clear_figure=True)

        with chart_col2:
            st.subheader("Drawdown")
            st.pyplot(plot_drawdown(df), clear_figure=True)

        st.subheader("Analysis Report")
        report = generate_report(ticker, metrics)
        st.write(report)

        with st.expander("Show Raw Data"):
            st.dataframe(df.tail(100), use_container_width=True)
    except Exception as exc:
        st.error(f"Error: {exc}")
else:
    st.info("Enter a ticker and click 'Run Analysis'.")
