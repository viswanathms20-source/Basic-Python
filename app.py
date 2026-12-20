
# 1. Import libraries

import streamlit as st
import pandas as pd
import joblib


# 2. Load trained model

model = joblib.load("model/titanic_model.pkl")


# 3. Page configuration

st.set_page_config(
    page_title="Titanic Survival Prediction",
    page_icon="🚢",
    layout="centered"
)


# 4. Application title

st.title("🚢 Titanic Survival Prediction")

st.write(
    "Enter passenger details to predict whether the passenger survived."
)


# 5. Create input form

with st.form("prediction_form"):

    st.subheader("Passenger Information")

    pclass = st.selectbox(
        "Passenger Class",
        [1, 2, 3]
    )

    sex = st.selectbox(
        "Gender",
        ["male", "female"]
    )

    age = st.number_input(
        "Age",
        min_value=0.0,
        max_value=100.0,
        value=25.0
    )

    sibsp = st.number_input(
        "Number of Siblings/Spouses",
        min_value=0,
        max_value=10,
        value=0
    )

    parch = st.number_input(
        "Number of Parents/Children",
        min_value=0,
        max_value=10,
        value=0
    )

    fare = st.number_input(
        "Ticket Fare",
        min_value=0.0,
        max_value=600.0,
        value=30.0
    )

    embarked = st.selectbox(
        "Boarding Port",
        ["S", "C", "Q"]
    )

    submit = st.form_submit_button("Predict Survival")


# 6. Prediction

if submit:

    input_data = pd.DataFrame({
        "pclass": [pclass],
        "sex": [sex],
        "age": [age],
        "sibsp": [sibsp],
        "parch": [parch],
        "fare": [fare],
        "embarked": [embarked]
    })

    prediction = model.predict(input_data)

    probability = model.predict_proba(input_data)

    survival_probability = probability[0][1] * 100

    st.subheader("Prediction Result")

    if prediction[0] == 1:

        st.success("Passenger is predicted to SURVIVE!")

    else:

        st.error("Passenger is predicted NOT TO SURVIVE.")

    st.write(
        f"Survival Probability: {survival_probability:.2f}%"
    )

    st.progress(float(probability[0][1]))

    st.write(
        f"Death Probability: {probability[0][0] * 100:.2f}%"
    )
