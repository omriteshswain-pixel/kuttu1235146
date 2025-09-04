import streamlit as st

# Page setup
st.set_page_config(page_title="Love App", page_icon="❤️", layout="centered")

# Greeting text
st.markdown(
    "<h2 style='text-align:center;'>Hello Krishangi<br>Greetings from Om</h2>",
    unsafe_allow_html=True
)

# Heart button
if st.button("❤️ Click Me"):
    st.markdown(
        "<h3 style='text-align:center; color:red;'>LOVE U ❤️</h3>",
        unsafe_allow_html=True
    )
