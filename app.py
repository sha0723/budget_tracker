import streamlit as st
import pandas as pd
from datetime import date

# Title
st.title("💰 Personal Budget Tracker")

# Initialize session state
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# Section: Add Expense
st.subheader("Add a New Expense")

expense_date = st.date_input("Date", value=date.today())
item = st.text_input("Expense Item")
amount = st.text_input("Amount Spent (RM)")

# Submit button
if st.button("Add Expense"):
    try:
        # Convert amount to float
        amount_value = float(amount)

        # Check if negative
        if amount_value < 0:
            raise ValueError("Negative amount not allowed")

        # Save data
        st.session_state.expenses.append({
            "Date": expense_date,
            "Expense Item": item,
            "Amount Spent (RM)": amount_value
        })

        st.success(f"Expense '{item}' added successfully!")

    except ValueError:
        st.error("Please enter a valid positive number for Amount.")

# Section: Display Table
st.subheader("Expense Summary")

if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)
    st.table(df)

    # Calculate total
    total = df["Amount Spent (RM)"].sum()
    st.write(f"### Total Expenses: RM {total:.2f}")
else:
    st.info("No expenses added yet.")