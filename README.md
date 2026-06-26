#  House Price Prediction using Machine Learning

##  Project Overview

This project predicts house prices based on various housing features such as area, number of bedrooms, bathrooms, parking availability, furnishing status, and other amenities.

A Machine Learning model was trained on a housing dataset and deployed using Streamlit to provide real-time house price predictions through an interactive web application.

---

##  Features

* Data preprocessing and cleaning
* Exploratory Data Analysis (EDA)
* Categorical feature encoding
* Multiple model comparison
* House price prediction using Machine Learning
* Interactive Streamlit web application

---

##  Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Streamlit
* Pickle

---

##  Dataset Features

The model uses the following input features:

* Area
* Bedrooms
* Bathrooms
* Stories
* Main Road Access
* Guest Room
* Basement
* Hot Water Heating
* Air Conditioning
* Parking
* Preferred Area
* Furnishing Status

---

##  Machine Learning Model

The project uses a **Random Forest Regressor** for predicting house prices.

### Model Evaluation

* Evaluation Metric: R² Score
* Best Model: Random Forest Regressor

---

##  Project Structure

House-Price-Prediction/

├── app.py

├── house_price_model.pkl

├── Housing.csv

├── requirements.txt

└── README.md

---

##  How to Run the Project

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit application

```bash
streamlit run app.py
```

---

## Streamlit Application

Users can enter house details through the web interface and receive an estimated house price instantly.

---

##  Future Improvements

* Hyperparameter tuning
* Model deployment on cloud
* Batch prediction using CSV upload
* Feature importance visualization

---

##Author

**ISHIKA SINGHAL**

