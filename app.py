import streamlit as st

st.set_page_config(page_title="BMI Calculator", layout="centered")

st.title("🧮 BMI Calculator")
st.write("Calculate your Body Mass Index (BMI) easily.")

col1, col2 = st.columns(2)

with col1:
    weight = st.number_input("Weight (kg)", min_value=1.0)

with col2:
    height_cm = st.number_input("Height (cm)", min_value=1.0)

if st.button("Calculate BMI"):
    height_m = height_cm / 100  # Convert height to meters
    bmi = weight / (height_m ** 2)

    st.markdown(f"### 📊 Your BMI: **{bmi:.2f}**")

    if bmi < 18.5:
        st.warning("🟡 Category: Underweight")
        st.info("You may need to gain some weight for better health.")
    elif bmi < 25:
        st.success("🟢 Category: Normal Weight")
        st.info("Great! You are in a healthy weight range.")
    elif bmi < 30:
        st.warning("🟠 Category: Overweight")
        st.info("Consider regular exercise and a balanced diet.")
    else:
        st.error("🔴 Category: Obese")
        st.info("It is recommended to consult a healthcare professional.")