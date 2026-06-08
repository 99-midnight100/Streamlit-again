import streamlit as st

st.title("Welcome to AI")

name = st.text_input("Enter your name")

if name:
    st.write("Welcome,", name)

if st.button("Show Details"):
    if name:
        st.write("Student Name:", name)
        st.write("Class: 12th")
        st.write("Section: A")
    else:
        st.warning("Please enter your name first.")
