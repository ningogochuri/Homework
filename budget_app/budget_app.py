import streamlit as st
import pandas as pd

st.title("Personal Budget Tracker")
st.caption("Track your daily expenses and manage your budget.")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

with st.sidebar:
    st.header("Add New Expense")

    expense_name = st.text_input("Expense name:")

    amount = st.number_input(
        "Amount:",
        min_value=0.0,
        step=0.5
    )

    category = st.selectbox(
        "Category:",
        ["Food", "Transport", "Other"]
    )

    if st.button("Add Expense"):
        if expense_name.strip() and amount > 0:
            st.session_state.expenses.append({
                "Name": expense_name,
                "Amount": amount,
                "Category": category
            })
            st.success("Expense added successfully!")
        else:
            st.warning("Please enter a name and amount.")

    if st.button("Clear All Expenses"):
        st.session_state.expenses = []

st.subheader("Your Expenses")

if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)

    selected_category = st.selectbox(
        "Filter by category:",
        ["All", "Food", "Transport", "Other"]
    )

    if selected_category != "All":
        filtered_df = df[df["Category"] == selected_category]
    else:
        filtered_df = df

    st.dataframe(filtered_df)

    total = df["Amount"].sum()

    st.metric(
        label="Total Expenses",
        value=f"${total:.2f}"
    )

else:
    st.info("No expenses added yet.")