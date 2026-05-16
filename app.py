import streamlit as st
from datetime import date

# Page title
st.title("💰 Personal Expense Tracker")

# Store transactions
if "transactions" not in st.session_state:
    st.session_state.transactions = []

# Sidebar menu
menu = st.sidebar.selectbox(
    "Menu",
    ["Home", "Add Transaction", "View Transactions", "Summary"]
)

# ---------------- HOME PAGE ----------------

if menu == "Home":

    st.header("Welcome")

    st.write("This app helps users track income and expenses.")

# ---------------- ADD TRANSACTION ----------------

elif menu == "Add Transaction":

    st.header("Add New Transaction")

    transaction_type = st.selectbox(
        "Transaction Type",
        ["Income", "Expense"]
    )

    # Income or Expense category
    if transaction_type == "Income":

        category = st.text_input("Income Source")

    else:

        category = st.selectbox(
            "Expense Category",
            ["Food", "Travel", "Shopping",
             "Bills", "Education",
             "Medical", "Others"]
        )

    amount = st.number_input(
        "Amount",
        min_value=0.0
    )

    transaction_date = st.date_input(
        "Date",
        value=date.today()
    )

    description = st.text_area("Description")

    # Add button
    if st.button("Add Transaction"):

        transaction = {
            "type": transaction_type,
            "category": category,
            "amount": amount,
            "date": str(transaction_date),
            "description": description
        }

        st.session_state.transactions.append(transaction)

        st.success("Transaction Added Successfully")

# ---------------- VIEW TRANSACTIONS ----------------

elif menu == "View Transactions":

    st.header("Transaction History")

    if st.session_state.transactions:

        for t in st.session_state.transactions:

            st.write("----------------------------")

            st.write("Type:", t["type"])

            st.write("Category:", t["category"])

            st.write("Amount:", t["amount"])

            st.write("Date:", t["date"])

            st.write("Description:", t["description"])

    else:

        st.warning("No transactions available")

# ---------------- SUMMARY ----------------

elif menu == "Summary":

    st.header("Financial Summary")

    total_income = 0
    total_expense = 0

    # Calculate totals
    for t in st.session_state.transactions:

        if t["type"] == "Income":

            total_income += t["amount"]

        else:

            total_expense += t["amount"]

    balance = total_income - total_expense

    # Display totals
    st.subheader(f"Total Income: ₹ {total_income}")

    st.subheader(f"Total Expense: ₹ {total_expense}")

    st.subheader(f"Balance: ₹ {balance}")

    # Category-wise expense summary
    st.header("Category-wise Expenses")

    category_summary = {}

    for t in st.session_state.transactions:

        if t["type"] == "Expense":

            category = t["category"]

            if category not in category_summary:

                category_summary[category] = 0

            category_summary[category] += t["amount"]

    # Display category summary
    if category_summary:

        for category in category_summary:

            st.write(
                category,
                " : ₹ ",
                category_summary[category]
            )

    else:

        st.info("No expense data available")