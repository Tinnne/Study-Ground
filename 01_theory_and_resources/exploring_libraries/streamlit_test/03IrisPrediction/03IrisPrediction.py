import streamlit as st
import numpy as np
import pandas as pd
from sklearn import datasets
from sklearn.ensemble import RandomForestClassifier

st.header("Simple Iris Flower Prediction App")
st.write("### This app predicts the **Iris Flower** type")

st.sidebar.header("User Input Parameters")

def user_input():
    """
    Docstring for user_input
    """
    sepal_length = st.sidebar.slider('sepal length', 4.3, 7.9, 5.4)
    sepal_width = st.sidebar.slider('sepal width', 2.0, 4.4, 3.4)
    petal_length = st.sidebar.slider('petal length', 1.0, 6.9, 1.3)
    petal_width = st.sidebar.slider('petal width', 0.1, 2.5, 0.2)
    data = {
        'sepal_length': sepal_length,
        'sepal_width': sepal_width,
        'petal_length': petal_length,
        'petaal_width': petal_width
    }
    features = pd.DataFrame(data, index=[0])
    return features

df = user_input()

st.subheader("User Input:")
st.write(df)

iris = datasets.load_iris()
x = iris.data
y = iris.target

clf = RandomForestClassifier()
clf.fit(x, y)

prediction = clf.predict(df)
prediction_proba = clf.predict_proba(df)

st.subheader('Prediction:')
st.write(f"#### The user input indicate: {iris.target_names[prediction][0].title()} flower")
st.write(f"#### With the confidence of: {prediction_proba.max():.2%}")