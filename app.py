import streamlit as st
import pandas as pd
import numpy as np
from predict import predict_diabetes

# ['age', 'glucose', 'bmi', 'skin_thickness', 'blood_pressure','diabetes']


st.title('Diabetes Prediction App')
st.image('./image/diabetes.jpg')
st.header('Enter your data below and check if you have diabetes or not.')
st.header('')
age=st.number_input('Enter your Age:',0,100,0)
st.write('')
glucose=st.number_input('Enter your Glucose Level:',0,400,80)
st.write('')
bmi=st.number_input('Enter your BMI:',0,100,0)
st.write('')
skin_thickness=st.number_input('Enter your Skin_Thickness (in mm):',0,200,0)
st.write('')
bp=st.number_input('Enter your Blood_pressure (Systolic):',0,200,0)
st.write('')

# pd.DataFrame({
#         'age':[age],
#         'glucose':[glucose],
#         'bmi':[bmi],
#         'skin_thickness':[skin_thickness],
#         'blood_pressure':[bp]
#         })

if st.button('Predict'):
    if age and glucose and bmi and skin_thickness and bp:
        data=[[age,glucose,bmi,skin_thickness,bp]]
        st.caption('Model_Accuracy:80%\n')
        st.caption('Model_pricision:75%\n')
        st.caption('Model_Recall:80%\n')
        predict_diabetes(data)
    else:
        st.error('Please enter valid input')
  
 
