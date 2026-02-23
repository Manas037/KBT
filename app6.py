import streamlit as st

st.markdown("""
<style>
            .stButton > button
            {
                background-color: purple;
                color: white;
                border-radius: 25%;
            }
            .stTitle > title{
                background-color: yellow;
                color: red;}
</style>
            """,unsafe_allow_html=True)

st.title("Simple Form")

st.write("Please fill out the form below:")
name = st.text_input("Name")
age = st.number_input("Age")
gender = st.selectbox("Gender", ["Male", "Female", "Other"]) 
DOB = st.date_input("Date of Birth")
if st.button("Submit"):
    st.write("Form submitted successfully!")