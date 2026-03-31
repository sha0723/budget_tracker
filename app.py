import streamlit as st
import pandas as pd
from datetime import date

st.title("💰 Personal Budget Tracker")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

st.subheader("Add a New Expense")

expense_date = st.date_input("Date", value=date.today())
item = st.text_input("Expense Item")
amount = st.text_input("Amount Spent (RM)")

if st.button("Add Expense"):
    try:
        amount_value = float(amount)

        if amount_value < 0:
            raise ValueError

        st.session_state.expenses.append({
            "Date": expense_date,
            "Expense Item": item,
            "Amount Spent (RM)": amount_value
        })

        st.success(f"✅ Expense '{item}' added successfully!")

    except:
        st.error("❌ Please enter a valid positive number for Amount.")

st.subheader("Expense Summary")

if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)

    st.dataframe(df.style.format({"Amount Spent (RM)": "{:.2f}"}))

    total = df["Amount Spent (RM)"].sum()

    st.markdown(f"Total Expenses: RM {total:.2f}")

else:
    st.info("No expenses added yet.")
