import streamlit as st
st.title("WELCOME TO SPENDWISE")
income = st.number_input("please enter your income : ")
expenses = st.number_input("please enter your expenses : ")
remaining_balance = income - expenses
st.write(f'your remaining balance is : {remaining_balance}')
