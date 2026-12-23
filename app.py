
import streamlit as st
import pandas as pd
import plotly.express as px
import datetime

from ai_categorizer import predict_category

from database import (
    create_table,
    add_expense,
    get_expenses,
    delete_expense
)

from analysis import (
    total_expenses,
    average_expense,
    highest_expense,
    category_wise_expenses,
    monthly_expenses,
    highest_spending_category
)

from budget import (
    create_budget_table,
    set_budget,
    get_budget
)


# ==================================
# PAGE CONFIGURATION
# ==================================

st.set_page_config(
    page_title="AI Expense Tracker",
    page_icon="💰",
    layout="wide"
)

st.title("💰 AI Expense Tracker")
st.caption(
    "Manage expenses, analyze spending and track your monthly budget."
)
st.divider()


# ==================================
# DATABASE INITIALIZATION
# ==================================

create_table()
create_budget_table()


# ==================================
# ADD NEW EXPENSE
# ==================================

st.subheader("Add New Expense")

with st.form("expense_form"):

    date = st.date_input("Expense Date")

    description = st.text_input("Expense Description")

    # AI Category Prediction
    if description.strip():
        predicted_category = predict_category(description)

        st.info(
            f"🤖 AI Suggested Category: {predicted_category}"
        )

    category = st.selectbox(
        "Select Category",
        [
            "Food",
            "Transport",
            "Bills",
            "Entertainment",
            "Shopping",
            "Other"
        ]
    )

    amount = st.number_input(
        "Enter Amount",
        min_value=0.0,
        step=10.0
    )

    submitted = st.form_submit_button("Add Expense")

    if submitted:

        if not description.strip():
            st.error("Enter expense description.")

        elif amount <= 0:
            st.error("Amount must be greater than zero.")

        else:
            add_expense(
                str(date),
                description.strip(),
                category,
                amount
            )

            st.success("Expense saved successfully!")
            st.rerun()


# ==================================
# EXPENSE HISTORY
# ==================================

records = get_expenses()

df = pd.DataFrame(
    records,
    columns=[
        "ID",
        "Date",
        "Description",
        "Category",
        "Amount"
    ]
)

st.subheader("Expense History")

st.dataframe(
    df,
    width="stretch",
    hide_index=True
)


# ==================================
# DAY 14: EXPENSE OVERVIEW
# ==================================

st.header("📊 Expense Overview")

if not df.empty:

    total = total_expenses()
    average = average_expense()
    highest = highest_expense()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Expenses",
        f"₹{total:,.2f}"
    )

    col2.metric(
        "Average Expense",
        f"₹{average:,.2f}"
    )

    if highest:
        col3.metric(
            "Highest Expense",
            f"₹{highest[4]:,.2f}"
        )
    else:
        col3.metric(
            "Highest Expense",
            "₹0.00"
        )

    # Category-wise analysis
    st.subheader("Category-wise Expenses")

    category_data = category_wise_expenses()

    category_df = pd.DataFrame(
        list(category_data.items()),
        columns=["Category", "Amount"]
    )

    st.bar_chart(
        category_df,
        x="Category",
        y="Amount"
    )

    st.dataframe(
        category_df,
        width="stretch",
        hide_index=True
    )

    # Monthly analysis
    st.subheader("Monthly Expenses")

    monthly_data = monthly_expenses()

    monthly_df = pd.DataFrame(
        list(monthly_data.items()),
        columns=["Month", "Amount"]
    )

    if not monthly_df.empty:

        st.bar_chart(
            monthly_df,
            x="Month",
            y="Amount"
        )

        st.dataframe(
            monthly_df,
            width="stretch",
            hide_index=True
        )

else:
    st.info("Add an expense to see your analysis.")


# ==================================
# DELETE EXPENSE
# ==================================

st.subheader("Delete Expense")

if not df.empty:

    selected_id = st.selectbox(
        "Select Expense ID",
        df["ID"].tolist()
    )

    if st.button("Delete Expense"):

        delete_expense(selected_id)

        st.success("Expense deleted successfully!")
        st.rerun()


# ==================================
# DAY 6: INTERACTIVE DASHBOARD
# ==================================

st.header("📊 Interactive Expense Dashboard")

if not df.empty:

    dashboard_df = df.copy()

    dashboard_df["Date"] = pd.to_datetime(
        dashboard_df["Date"]
    )

    st.subheader("Filter Expenses")

    col1, col2 = st.columns(2)

    with col1:
        categories = st.multiselect(
            "Select Categories",
            dashboard_df["Category"].unique(),
            default=dashboard_df["Category"].unique()
        )

    with col2:
        date_range = st.date_input(
            "Select Date Range",
            value=(
                dashboard_df["Date"].min().date(),
                dashboard_df["Date"].max().date()
            ),
            key="dashboard_date_range"
        )

    # Apply filters
    filtered_df = dashboard_df[
        dashboard_df["Category"].isin(categories)
    ]

    if len(date_range) == 2:

        filtered_df = filtered_df[
            (filtered_df["Date"].dt.date >= date_range[0]) &
            (filtered_df["Date"].dt.date <= date_range[1])
        ]

    st.divider()

    if not filtered_df.empty:

        # Dashboard metrics
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Spending",
            f"₹{filtered_df['Amount'].sum():,.2f}"
        )

        col2.metric(
            "Transactions",
            len(filtered_df)
        )

        col3.metric(
            "Average Spending",
            f"₹{filtered_df['Amount'].mean():,.2f}"
        )

        st.divider()

        # Category Pie Chart
        st.subheader("Spending by Category")

        category_chart = (
            filtered_df.groupby("Category")["Amount"]
            .sum()
            .reset_index()
        )

        fig1 = px.pie(
            category_chart,
            names="Category",
            values="Amount",
            hole=0.4,
            title="Category Distribution"
        )

        st.plotly_chart(
            fig1,
            width="stretch"
        )

        # Monthly Bar Chart
        st.subheader("Monthly Spending")

        filtered_df = filtered_df.copy()

        filtered_df["Month"] = (
            filtered_df["Date"].dt.to_period("M").astype(str)
        )

        monthly_chart = (
            filtered_df.groupby("Month")["Amount"]
            .sum()
            .reset_index()
        )

        fig2 = px.bar(
            monthly_chart,
            x="Month",
            y="Amount",
            title="Monthly Expense Overview",
            text_auto=True
        )

        st.plotly_chart(
            fig2,
            width="stretch"
        )

        # Daily Spending Line Chart
        st.subheader("Daily Spending Trend")

        daily_chart = (
            filtered_df.groupby(
                filtered_df["Date"].dt.date
            )["Amount"]
            .sum()
            .reset_index()
        )

        daily_chart.columns = ["Date", "Amount"]

        fig3 = px.line(
            daily_chart,
            x="Date",
            y="Amount",
            markers=True,
            title="Daily Spending Trend"
        )

        st.plotly_chart(
            fig3,
            width="stretch"
        )

    else:
        st.warning("No expenses found for selected filters.")

else:
    st.info("Add expenses to view your dashboard.")


# ==================================
# DAY 12: AI EXPENSE INSIGHTS
# ==================================

st.header("🤖 AI Expense Insights")

result = highest_spending_category()

if result:

    category, amount = result

    st.success(
        f"Your highest spending category is {category} "
        f"with ₹{amount:,.2f}"
    )

else:
    st.info("Add expenses to see your insights.")


# ==================================
# DAY 13: MONTHLY BUDGET MANAGEMENT
# ==================================

st.header("💰 Monthly Budget Management")

current_month = datetime.date.today().strftime("%Y-%m")

budget_amount = st.number_input(
    "Enter Your Monthly Budget (Rs.)",
    min_value=0.0,
    value=float(get_budget(current_month) or 5000.0),
    step=500.0
)

if st.button("Save Budget"):

    set_budget(current_month, budget_amount)

    st.success("Monthly budget saved successfully!")

saved_budget = get_budget(current_month)

expenses = total_expenses()

remaining = saved_budget - expenses

col1, col2, col3 = st.columns(3)

col1.metric(
    "Monthly Budget",
    f"₹{saved_budget:,.2f}"
)

col2.metric(
    "Total Spent",
    f"₹{expenses:,.2f}"
)

col3.metric(
    "Remaining",
    f"₹{remaining:,.2f}"
)

if saved_budget > 0:

    if remaining >= 0:
        st.success("You are within your monthly budget!")

    else:
        st.warning("You have exceeded your monthly budget!")

else:
    st.info("Please set your monthly budget.")
