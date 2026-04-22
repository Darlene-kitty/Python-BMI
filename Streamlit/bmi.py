import streamlit as st
st.title("Welcome to my bmi Application")
st.subheader("Lets have fun calculating your bmi")

weight=st.number_input("Enter your weight in kg")
status= st.radio("Select your height format", ("centimeters", "meters", "inches"))

try:
    if status == "centimeters":
        height=st.number_input("Enter your height in cm")/100
    elif status == "meters":
        height=st.number_input("Enter your height in m")
    else:
        height=st.number_input("Enter your height in inches")* 0.3048
    
    if(st.button("Calculator")):
        bmi= weight/(height**2)
        st.write(f"Your bmi is : {format(round(bmi))}")
        if bmi<16:
            st.write("You are severely underweight")
        elif bmi>=16 and bmi<18.5:
            st.write("You are underweight")
        elif bmi>=18.5 and bmi<25:
            st.write("You have normal weight")
        elif bmi>=25 and bmi<30:
            st.write("You are overweight")  
        else:
            st.write("You are obese")  
    #st.balloons()   
except:
    print("Oups !! An error occurred. Please check your inputs and try again.")


