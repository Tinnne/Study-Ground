import streamlit as st
import yfinance as yf
import pandas as pd

st.write(
"""
# Simple Stock App
Closing and volume of Apple
---
[Apple][1]'s Website
[2]


[1]:https://apple.com
[2]:https://streamlit.com
"""
)

ticker = 'AAPL'
tickerData = yf.Ticker(ticker)
ticker_df = tickerData.history(period='1d')

st.write("## Closing Price")
Close = st.line_chart(ticker_df.Close)
st.write("## Volume")
Volume = st.line_chart(ticker_df.Volume)