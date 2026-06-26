import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("house_price_model.pkl", "rb"))

# App Title
st.title("🏠 House Price Prediction App")

st.write("Enter the house details below to predict the price.")

# User Inputs
area = st.number_input("Area (in sq ft)", min_value=500, value=1000)

bedrooms = st.slider("Number of Bedrooms", 1, 10, 3)

bathrooms = st.slider("Number of Bathrooms", 1, 10, 2)

stories = st.slider("Number of Stories", 1, 5, 2)

mainroad = st.selectbox(
    "Connected to Main Road?",
    ["Yes", "No"]
)

guestroom = st.selectbox(
    "Guest Room Available?",
    ["Yes", "No"]
)

basement = st.selectbox(
    "Basement Available?",
    ["Yes", "No"]
)

hotwaterheating = st.selectbox(
    "Hot Water Heating Available?",
    ["Yes", "No"]
)

airconditioning = st.selectbox(
    "Air Conditioning Available?",
    ["Yes", "No"]
)

parking = st.slider("Parking Spaces", 0, 5, 1)

prefarea = st.selectbox(
    "Located in Preferred Area?",
    ["Yes", "No"]
)

furnishingstatus = st.selectbox(
    "Furnishing Status",
    ["furnished", "semi-furnished", "unfurnished"]
)

# Encoding Inputs

yes_no = {"Yes": 1, "No": 0}

mainroad = yes_no[mainroad]
guestroom = yes_no[guestroom]
basement = yes_no[basement]
hotwaterheating = yes_no[hotwaterheating]
airconditioning = yes_no[airconditioning]
prefarea = yes_no[prefarea]

furnishing_map = {
    "furnished": 0,
    "semi-furnished": 1,
    "unfurnished": 2
}

furnishingstatus = furnishing_map[furnishingstatus]

# Prediction Button

if st.button("Predict Price"):

    input_data = np.array([[
        area,
        bedrooms,
        bathrooms,
        stories,
        mainroad,
        guestroom,
        basement,
        hotwaterheating,
        airconditioning,
        parking,
        prefarea,
        furnishingstatus
    ]])

    prediction = model.predict(input_data)

    st.success(
        f"Estimated House Price: ₹ {prediction[0]:,.0f}"
    )