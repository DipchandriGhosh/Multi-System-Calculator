import streamlit as st
from functions import convert_number, calculate_numbers

st.title("🔢 Number System Converter & Calculator")

# Step 1: Ask user what they want to do
choice = st.radio("What do you want to do?", ["Conversion", "Calculation"])

# Step 2: Conversion Mode
if choice == "Conversion":
    st.subheader("🔄 Number System Conversion")

    number = st.text_input("Enter the number:")
    from_base = st.selectbox("From Base:", ["Binary", "Decimal", "Octal", "Hexadecimal"])
    to_base = st.selectbox("To Base:", ["Binary", "Decimal", "Octal", "Hexadecimal"])

    if st.button("Convert"):
        result = convert_number(number, from_base, to_base)
        st.success(f"Result in {to_base}: {result}")

# Step 3: Calculation Mode
elif choice == "Calculation":
    st.subheader("🧮 Number System Calculation")

    num1 = st.text_input("Enter first number:")
    num2 = st.text_input("Enter second number:")
    base = st.selectbox("Choose Base:", ["Binary", "Decimal", "Octal", "Hexadecimal"])
    operation = st.selectbox("Operation:", ["Addition", "Subtraction", "Multiplication", "Division"])

    if st.button("Calculate"):
        result = calculate_numbers(num1, num2, base, operation)
        st.success(f"Result in {base}: {result}")
