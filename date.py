from datetime import timedelta
import streamlit as st

st.title('This is a date calculation')

Start_date = st.date_input("Select the start date")

Title = st.selectbox(
    "What is your Title type?",
    ['Select...', 'Trade', 'Adv'])

def add_working_days(start_date, days):
    current_date = start_date
    
    added_days = 0
    while added_days < days:
        current_date += timedelta(days=1)
        if current_date.weekday() < 5:  # Mon-Fri = 0-4
            added_days += 1

    return current_date


if Title == 'Select...':
    pass

if Title == 'Trade':
    End_date = add_working_days(Start_date, 14)
    formatted_date = End_date.strftime("%d - %b - %Y")
    st.write(f"END Date: {formatted_date}")

if Title == 'Adv':
    End_date = add_working_days(Start_date, 30)
    formatted_date = End_date.strftime("%d - %b - %Y")
    st.write(f"END Date: {formatted_date}")
