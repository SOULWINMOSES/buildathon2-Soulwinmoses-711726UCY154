import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Budget Tracker", page_icon="💰")

st.title("💰 Student Expense & Budget Tracker")
st.write("Track your monthly allowance and daily spending easily.")

# Sidebar for setting monthly budget
st.sidebar.header("Budget Settings")
monthly_budget = st.sidebar.number_input("Monthly Allowance (₹)", min_value=500, value=5000, step=500)

# Store expenses while the app runs
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# Input form to add a new expense
st.subheader("➕ Add New Expense")
with st.form("expense_form", clear_on_submit=True):
    col1, col2, col3 = st.columns(3)
    with col1:
        item = st.text_input("Item Name", placeholder="e.g., Lunch, Bus pass")
    with col2:
        category = st.selectbox("Category", ["Food", "Travel", "Books & Study", "Entertainment", "Other"])
    with col3:
        amount = st.number_input("Amount (₹)", min_value=1, value=100, step=10)
    
    submitted = st.form_submit_button("Add Expense")
    if submitted and item:
        st.session_state.expenses.append({
            "Item": item,
            "Category": category,
            "Amount (₹)": amount
        })
        st.success(f"Added {item} (₹{amount})!")

# Display summary, table, and chart if expenses exist
if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)
    total_spent = df["Amount (₹)"].sum()
    remaining = monthly_budget - total_spent

    st.subheader("📊 Budget Summary")
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Budget", f"₹{monthly_budget}")
    m2.metric("Total Spent", f"₹{total_spent}")
    m3.metric("Remaining", f"₹{remaining}", delta=f"{remaining}")

    if remaining < 0:
        st.error("⚠️ You have exceeded your monthly budget!")

    st.subheader("📋 Expense History")
    st.dataframe(df, use_container_width=True)

    st.subheader("📈 Spending by Category")
    category_totals = df.groupby("Category")["Amount (₹)"].sum()
    st.bar_chart(category_totals)

    if st.button("Clear All Expenses"):
        st.session_state.expenses = []
        st.rerun()
else:
    st.info("No expenses added yet. Use the form above to add your first expense!")