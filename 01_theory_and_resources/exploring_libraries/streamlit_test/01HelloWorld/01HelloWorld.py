import streamlit as st
import pandas as pd
import numpy as np
import time

st.write("""
         # Hello World
         This is somewhat my first streamlit app 
         """)


progress_bar = st.sidebar.progress(0)
status_text = st.sidebar.empty()
last_row = np.random.rand(1,1)
chart = st.line_chart(last_row)

for i in range (1,101):
    new_row = last_row[-1:] + np.random.randn(5, 1).cumsum(axis=0)
    status_text.text(f"{i}% complete")
    chart.add_rows(new_row)
    progress_bar.progress(i)
    last_row = new_row
    time.sleep(0.05)

progress_bar.empty()

st.button("Rerun")