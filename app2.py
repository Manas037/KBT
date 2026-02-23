import streamlit as st

st.title("Welcome to basic streamlit app")

age = st.slider("Select your age ", 1, 100)
city = st.selectbox("Select your city ",["Delhi","Mumbai","Kolkata","Chennai"])

if st.button("Show details"):
    st.write("Age: ", age)
    st.write("City: ", city)