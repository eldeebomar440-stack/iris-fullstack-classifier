import streamlit as st
import requests

st.title("Iris Species Classifier 🌸")
st.write("Enter the flower measurements to predict its species.")

# Input fields for measurements
sepal_length = st.number_input("Sepal Length (cm)", min_value=0.0, format="%.2f")
sepal_width = st.number_input("Sepal Width (cm)", min_value=0.0, format="%.2f")
petal_length = st.number_input("Petal Length (cm)", min_value=0.0, format="%.2f")
petal_width = st.number_input("Petal Width (cm)", min_value=0.0, format="%.2f")

if st.button("Predict"):
    # Match the key "feature_array" expected by the FastAPI Pydantic model
    payload = {
        "feature_array": [sepal_length, sepal_width, petal_length, petal_width]
    }
    
    try:
        # Calling the API from inside Docker using the service name 'api'
        response = requests.post("http://api:8000/predict", json=payload)
        
        if response.status_code == 200:
            prediction = response.json()
            class_name = prediction.get('prediction', {}).get('class_name', 'Unknown')
            st.success(f"Predicted Species: {class_name.capitalize()}")
        else:
            st.error(f"Error from API: {response.text}")
    except Exception as e:
        st.error(f"Connection failed: {e}")