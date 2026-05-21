import streamlit as st

st.title("Chai Maker App")

# 1. Button Interaction
if st.button("Make Chai"):
    st.success("Your chai is being brewed!")

# 2. Checkbox with Conditional
add_masala = st.checkbox("Add Masala")
if add_masala:
    st.write("Masala added to your chai!")

# 3. Radio Buttons
tea_type = st.radio("Pick your chai base:", ["Milk", "Water", "Almond Milk"])
st.write(f"Selected base: {tea_type}")

# 4. Selection Box 
flavor = st.selectbox("Choose Flavor:", ["Adrak", "Kesar", "Tulsi"])
st.write(f"Selected flavor: {flavor}")

# 5. Slider (Parameters: Label, Min, Max, Default)
sugar = st.slider("Sugar level (spoon):", 0, 5, 4)
st.write(f"Selected sugar level: {sugar}")

# 6. Number Input with boundaries
cups = st.number_input("How many cups:", min_value=1, max_value=10, step=1)
st.write(f"Selected cups count: {cups}")

# 7. Uncontrolled Text Input with form submission triggers
name = st.text_input("Enter your name:")
if name:
    st.write(f"Welcome, {name}! Your chai is on the way.")

# 8. Date Picker Widget
dob = st.date_input("Select your date of birth")
st.write(f"Your date of birth: {dob}")