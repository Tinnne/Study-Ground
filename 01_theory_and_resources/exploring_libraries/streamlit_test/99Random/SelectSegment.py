import pandas as pd
import streamlit as st

st.markdown(
    """
    <style>
    section[data-testid="stSidebar"] {
        width: 500px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


car_list = pd.read_csv("CarMap.csv")

st.header("Car Selector")

brand = sorted(car_list.Merk.unique())
selected_brand = st.sidebar.segmented_control("Merk", brand, selection_mode="single")

car_type = sorted(car_list.loc[car_list["Merk"] == selected_brand, "Car"].unique())
selected_car = st.sidebar.segmented_control(
    "Tipe Mobil", car_type, selection_mode="single"
)

additional = sorted(
    car_list.loc[
        (car_list["Merk"] == selected_brand) & (car_list["Car"] == selected_car), "Add"
    ].unique()
)
selected_additional = st.sidebar.segmented_control(
    "Addition", additional, selection_mode="multi"
)

if selected_additional != []:
    df = car_list.loc[
        (car_list["Merk"] == selected_brand)
        & (car_list["Car"] == selected_car)
        & (car_list["Add"].isin(selected_additional))
    ].reset_index(drop=True)
else:
    df = car_list.loc[
        (car_list["Merk"] == selected_brand) & (car_list["Car"] == selected_car)
    ].reset_index(drop=True)

st.dataframe(df)
st.write(f"""
Brand = {selected_brand}
Car = {selected_car}
Add = {selected_additional}
""")
