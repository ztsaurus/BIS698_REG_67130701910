import streamlit as st
import pandas as pd
import joblib

# Load the trained model
model_filename = 'model-reg-67130701910.pkl' # Ensure this matches your saved model filename
try:
    loaded_model = joblib.load(model_filename)
    st.success(f"Model loaded successfully from: {model_filename}")
except FileNotFoundError:
    st.error(f"Error: Model file '{model_filename}' not found. Please ensure the model is saved in the same directory.")
    st.stop()

# Streamlit App Title
st.title('Sales Prediction App')
st.write('Enter the advertising budgets for YouTube, TikTok, and Instagram to predict sales.')

# Input widgets for features
st.sidebar.header('Input Features')
youtube = st.sidebar.slider('YouTube Budget ($)', 0.0, 300.0, 50.0)
tiktok = st.sidebar.slider('TikTok Budget ($)', 0.0, 50.0, 50.0) # Adjust max based on your data's range
instagram = st.sidebar.slider('Instagram Budget ($)', 0.0, 100.0, 50.0) # Adjust max based on your data's range

# Create a DataFrame for prediction
input_data = pd.DataFrame({
    'youtube': [youtube],
    'tiktok': [tiktok],
    'instagram': [instagram]
})

st.subheader('Input Data')
st.write(input_data)

# Make prediction
if st.button('Predict Sales'):
    predicted_sales = loaded_model.predict(input_data)
    st.subheader('Predicted Sales')
    st.metric(label="Estimated Sales ($)", value=f"{predicted_sales[0]:.2f}")
