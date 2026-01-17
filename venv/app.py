import streamlit as st

st.title("🎉 Streamlit works!")
st.write("If you see this page, Streamlit is installed correctly.")

number = st.slider("Pick a number", 0, 100)
st.write("You picked:", number)
