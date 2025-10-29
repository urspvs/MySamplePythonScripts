import streamlit as st

# Text
st.title("My Simple Streamlit App")

# Data
import pandas as pd
df = pd.DataFrame({'col1': [1, 2], 'col2': [4, 5]})
st.dataframe(df)

# Display some text
st.write("Welcome to a simple Streamlit example!")

# Create a slider widget
slider_value = st.slider("Select a number:", 0, 100, 50)
st.write(f"You selected: {slider_value}")

# Create a button widget
if st.button("Click me!"):
    st.write("Button clicked!")

    # Various input widgets
name = st.text_input("Enter your name")
age = st.slider("Select age", 0, 100, 25)
option = st.selectbox("Choose option", ["A", "B", "C"])
uploaded_file = st.file_uploader("Upload CSV")


