import streamlit as st

st.title("Simple chatbot: ")

Question = st.text_input("Ask me anything:")

if st.button("send"):
    st.write("You asked: ", Question)