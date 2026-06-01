
import streamlit as st
import google.genai as genai

GOOGLE_API_KEY = st.secrets["GOOGLEAPIKEY"]

client = genai.Client(api_key=GOOGLE_API_KEY)

st.title("Hello Streamlit!")


 


# Text input


name = st.text_input("Enter your name")


 


# Button interaction


if st.button("Greet me"):
   st.write(f"Hello, {name}!")


 


# Choose a color


color = st.selectbox("Pick a color", ["Red", "Green","Blue","Purple"])
st.write(f"You chose: {color}")


 


# Simple slider


value = st.slider("Pick a number", 0, 100)

st.write(f"Number selected: {value}")
prompt = f"which color i should use for summer comment in one sentence"
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents= prompt)

st.write(response.text)