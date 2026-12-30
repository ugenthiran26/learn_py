import streamlit as st

st.title("Welcome to Streamlit")
st.header("This is a simple Streamlit app")
st.write("Streamlit is an open-source app framework for Machine Learning and Data Science teams.")

name = st.text_input("Enter your name:")
if name:
    st.success(f"Hello, {name}! Welcome to streamlit.")

age = st.slider("Select your age:", 0, 100, 25)
st.write(f"You are {age} years old.")