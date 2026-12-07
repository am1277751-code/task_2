import requests
import streamlit as st

st.set_page_config(page_title="Iris Classifier", page_icon="🌸")
st.title("🌸 Iris Full-Stack Classifier")
st.write("Enter the four measurements in centimetres:")

sepal_length = st.number_input("Sepal length (cm)", min_value=0.0, value=5.1, step=0.1)
sepal_width = st.number_input("Sepal width (cm)", min_value=0.0, value=3.5, step=0.1)
petal_length = st.number_input("Petal length (cm)", min_value=0.0, value=1.4, step=0.1)
petal_width = st.number_input("Petal width (cm)", min_value=0.0, value=0.2, step=0.1)

API_URL = "http://api:8000/predict"

if st.button("Predict Species"):
    payload = {
        "feature_array": [sepal_length, sepal_width, petal_length, petal_width]
    }
    try:
        response = requests.post(API_URL, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        species = data["prediction"]["class_name"]
        st.success(f"Predicted Species: **{species}**")
    except Exception as e:
        st.error(f"Error calling API: {e}")