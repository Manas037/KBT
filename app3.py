import streamlit as st

st.title("Basic Calculator App")

num1 = st.number_input("Enter first number",) 
num2 = st.number_input("Enter second number",)

operation = st.selectbox("choose operation",["add","sub","mul","div"])

if st.button("Calculate"):
    if operation == "add":
        result = num1+num2
    elif operation == "sub":
        result = num1-num2
    elif operation == "mul":
        result = num1*num2
    elif operation == "div":
        if num2 != 0:
            result = num1/num2
        else:
            st.error("Error: Division by zero is not allowed.")

    st.write("Result: ", result)