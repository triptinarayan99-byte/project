from src.add import addition
from src.subtract import subtraction
from src.multiply import multiplication
from src.division import division
import streamlit as st

st.title("Calculator")


a = st.number_input("Enter the First Number : ", value=0)
b = st.number_input("Enter the Second Number : ", value=0)

option = st.selectbox(
    "Enter the Mathematical Operation you want to perform",
    ("Addition", "Subtraction", "multiplication", "division")
)

if st.button("Calculate"):
    if option == "Addition":
        result = addition(a, b)
    if option == "Subtraction":
        result = subtraction(a, b)
    if option == "multiplication":
        result = multiplication(a,b)
    if option == "division":
        result = division(a,b)
        
    st.write(f"Result : {result}")