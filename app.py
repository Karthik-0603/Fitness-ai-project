import streamlit as st
import pickle

model = pickle.load(open("fitness_model.pkl", "rb"))

st.title("AI Fitness & Diet Recommendation System")

age = st.number_input("Age", 10, 100)
gender = st.selectbox("Gender", ["Male", "Female"])
height = st.number_input("Height (cm)", 100, 220)
weight = st.number_input("Weight (kg)", 30, 150)
activity = st.selectbox("Activity Level", ["Low", "Medium", "High"])

def calculate_bmi(weight, height):
    return round(weight / ((height / 100) ** 2), 2)

if st.button("Get Recommendation"):
    bmi = calculate_bmi(weight, height)

    gender_val = 1 if gender == "Male" else 0
    activity_val = {"Low": 1, "Medium": 2, "High": 0}[activity]

    prediction = model.predict([[age, gender_val, height, weight, bmi, activity_val]])

    goal = "Weight Loss" if prediction[0] == 1 else "Maintain"

    st.success(f"Your BMI: {bmi}")
    st.info(f"Recommended Goal: {goal}")

    if goal == "Weight Loss":
        st.write("🥗 Eat low-carb diet")
        st.write("🏃 Do cardio workouts")
    else:
        st.write("🥗 Balanced diet")
        st.write("🏋️ Light exercise")
