import streamlit as st

st.title("Hello, programmers!")
st.subheader("Ready to code?")
st.text("Welcome to my first interactive app")

st.write("Choose your favorite programming language")

language = st.selectbox(
    "What is your favorite programming language?",
    ['Select...', 'Python', 'JavaScript', 'C++', 'HTML', 'React']
)
if language == 'Select...':
    pass
else:
    st.write(f'You selected {language}. Great!')
    st.success('Language selected.')