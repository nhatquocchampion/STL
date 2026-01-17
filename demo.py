import streamlit as st

st.set_page_config(page_title="BMI Calculator", page_icon="⚖️")

st.title("⚖️ BMI Calculator")
st.write("Enter your height and weight to calculate your BMI.")

# Input
height = st.number_input(
    "Height (meters)",
    min_value=0.5,
    max_value=2.5,
    step=0.01
)

weight = st.number_input(
    "Weight (kg)",
    min_value=10.0,
    max_value=300.0,
    step=0.5
)

# Button
if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height ** 2)
        st.success(f"Your BMI is: **{bmi:.2f}**")

        # Classification
        if bmi < 18.5:
            st.info("🟡 Classification: **Underweight (Gầy)**")
        elif 18.5 <= bmi <= 24.9:
            st.success("🟢 Classification: **Normal (Bình thường)**")
        elif 25 <= bmi <= 29.9:
            st.warning("🟠 Classification: **Overweight (Thừa cân)**")
        else:
            st.error("🔴 Classification: **Obese (Ngoài phạm vi bài yêu cầu)**")
    else:
        st.error("Height must be greater than 0.")
