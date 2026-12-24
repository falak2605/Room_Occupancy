import io
import urllib.request
import zipfile

import pandas as pd
import streamlit as st
from sklearn.linear_model import LogisticRegression

URL = "https://archive.ics.uci.edu/static/public/357/occupancy+detection.zip"
COLS = ["Temperature", "CO2", "CO2_change"]


@st.cache_resource
def load_model():
    raw = urllib.request.urlopen(URL).read()
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        train = pd.read_csv(z.open("datatraining.txt"))
    train["CO2_change"] = train["CO2"].diff(10).fillna(0)
    return LogisticRegression(max_iter=1000).fit(train[COLS], train["Occupancy"])


st.title("Is the room occupied?")
st.write("Set the sensor readings and see what the model decides.")

temperature = st.slider("Temperature (°C)", 19.0, 25.0, 21.0, 0.1)
co2 = st.slider("CO2 (ppm)", 400, 2000, 600, 10)
change = st.slider("CO2 change over 10 minutes (ppm)", -300, 300, 0, 5)
threshold = st.slider("Decision threshold", 0.05, 0.95, 0.20, 0.05)

row = pd.DataFrame([[temperature, co2, change]], columns=COLS)
probability = load_model().predict_proba(row)[0, 1]

st.metric("Probability of occupancy", f"{probability:.0%}")
if probability >= threshold:
    st.success("Occupied: keep the lights available")
else:
    st.info("Empty: the lights can go off")

st.caption(
    "Limitation: on a later test period this model kept lights on for about "
    "52% of empty readings. This page shows single readings, without the "
    "5-reading hold."
)
