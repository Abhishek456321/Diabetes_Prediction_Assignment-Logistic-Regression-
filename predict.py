import numpy as np
import joblib as jb
import streamlit as st

model=jb.load('./ML_MODEL/diabetes_prediction.pkl')

def predict_diabetes(input):
    result=model.predict(input)
    if result[0]==0:
        st.success('Diabetes:->  NO')
    else:
        st.success('Diabetes:->  Chance of Diabetes , Please visit your doctor.')
