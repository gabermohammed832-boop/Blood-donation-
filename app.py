import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Blood Donation Predictor", layout="centered")
st.title("Blood Donation Predictor")
st.caption("Dataset: Blood Transfusion Service Center")
st.info("Educational demo only. Not for medical use.")

recency = st.number_input("Recency (months)", min_value=0, max_value=200, value=9)
frequency = st.number_input(
    "Frequency (times)", min_value=0, max_value=200, value=4
)
monetary = st.number_input(
    "Monetary (c.c. blood)", min_value=0, max_value=50000, value=1000
)
time_m = st.number_input("Time (months)", min_value=0, max_value=200, value=24)

if st.button("Predict", type="primary"):
  score = (
      max(0.0, (12 - recency) * 0.08)
      + min(frequency * 0.12, 0.8)
      + min(monetary / 2500.0, 0.5)
      - max(0.0, (time_m - 60) * 0.005)
  )
  prob = float(1 / (1 + np.exp(-score + 0.6)))
  pred = 1 if prob >= 0.5 else 0
  conf = (prob if pred == 1 else 1 - prob) * 100
  st.success(
      "Likely to Donate (1)" if pred == 1 else "Unlikely to Donate (0)"
  )
  st.metric("Confidence", f"{conf:.2f}%")
