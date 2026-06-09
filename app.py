import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

st.title("📈 Real-Time Stock Dashboard")

symbol = st.text_input("Enter Stock Symbol", "AAPL")

data = yf.download(symbol, period="1mo", progress=False)

if not data.empty:

    st.subheader("Latest Data")
    st.dataframe(data.tail())

    # DataFrame -> Series conversion
    close_prices = data["Close"].squeeze()

    st.subheader("Current Price")
    st.write(f"${float(close_prices.iloc[-1]):.2f}")

    st.subheader("Closing Price Chart")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=close_prices,
            mode="lines",
            name="Close Price"
        )
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.error("No data found")