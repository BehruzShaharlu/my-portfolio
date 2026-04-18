import streamlit as st

st.set_page_config(page_title="1-Rep Max Calculator", page_icon="💪")

st.title("1-Rep Max Calculator")
st.write("Welcome to the 1-Rep Max Calculator! Here you can calculate your estimated 1-rep max for excercises based on your current performance.")
st.markdown("---")    
st.write("**Lifting Stats**")
excercise_weight = st.number_input("Max Excercise Weight (+kg)", value=20)
reps = st.slider("Reps performed", 1, 10, 5)

one_rm = excercise_weight * (1 + reps/30)
st.success(f"Estimated 1-Rep Max: {round(one_rm, 1)} kg")

# The standard mapping of % to Max Reps
reps_list = [1, 2, 4, 6, 8, 10, 12, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 100]

repmaxes = {
    "Percentage": ["100%", "95%", "90%", "85%", "80%", "75%", "70%", "65%", "60%", "55%", "50%", "45%", "40%", "35%", "30%", "25%", "20%", "15%", "10%"],
    "Weight": [f"{round(one_rm * (p/100), 1)} kg" for p in range(100, 5, -5)],
    "Estimated Max Reps": reps_list
}

st.table(repmaxes)