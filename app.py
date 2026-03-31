import streamlit as st
import pandas as pd
from datetime import date

# -----------------------------
# Page Title
# -----------------------------
st.title("💰 Personal Budget Tracker")

# -----------------------------
# Initialize Session State
# -----------------------------
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# -----------------------------
# Add Expense Section
# -----------------------------
st.subheader("Add a New Expense")

expense_date = st.date_input("Date", value=date.today())
item = st.text_input("Expense Item")
amount = st.text_input("Amount Spent (RM)")

# -----------------------------
# Submit Button with Validation
# -----------------------------
if st.button("Add Expense"):
    try:
        # Convert input to float
        amount_value = float(amount)

        # Check for negative value
        if amount_value < 0:
            raise ValueError

        # Save data
        st.session_state.expenses.append({
            "Date": expense_date,
            "Expense Item": item,
            "Amount Spent (RM)": amount_value
        })

        st.success(f"✅ Expense '{item}' added successfully!")

    except:
        st.error("❌ Please enter a valid positive number for Amount.")

# -----------------------------
# Expense Summary Section
# -----------------------------
st.subheader("Expense Summary")

if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)

    # ✅ THIS LINE FIXES YOUR 4 DECIMAL PROBLEM
    st.dataframe(df.style.format({"Amount Spent (RM)": "{:.2f}"}))

    # Calculate total
    total = df["Amount Spent (RM)"].sum()

    st.markdown(f"### 💵 Total Expenses: RM {total:.2f}")

else:
    st.info("No expenses added yet.")
