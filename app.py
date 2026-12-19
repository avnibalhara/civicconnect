
import streamlit as st
import pandas as pd
import plotly.express as px

from database import (
    create_table,
    add_complaint,
    get_complaints,
    update_status
)

from classifier import (
    predict_category,
    predict_priority
)


# PAGE CONFIGURATION

st.set_page_config(
    page_title="CivicConnect",
    page_icon="🏙️",
    layout="wide"
)


# INITIALIZE DATABASE

create_table()


# HEADER

st.title("🏙️ CivicConnect")

st.subheader("Making our cities better, one complaint at a time.")

st.markdown("""
Report civic problems, track complaints and help
make your neighbourhood a better place.
""")

st.divider()


# NAVIGATION

tab1, tab2, tab3 = st.tabs([
    "📝 Report a Problem",
    "🔍 Track Complaint",
    "📊 Admin Dashboard"
])


# TAB 1: REPORT A PROBLEM

with tab1:

    st.header("Report a Civic Issue")

    with st.form("complaint_form"):

        name = st.text_input("Your Name")

        location = st.text_input(
            "Location of the Problem"
        )

        description = st.text_area(
            "Describe the Problem",
            placeholder="Example: There is a large pothole near the market..."
        )

        submitted = st.form_submit_button(
            "Submit Complaint"
        )

        if submitted:

            if not name.strip() or not location.strip() or not description.strip():

                st.error("Please fill in all the fields.")

            else:

                category = predict_category(description)

                priority = predict_priority(description)

                complaint_id = add_complaint(
                    name,
                    location,
                    description,
                    category,
                    priority
                )

                st.success("Complaint submitted successfully!")

                st.info(f"Your Complaint ID is: {complaint_id}")

                st.write("Category:", category)

                st.write("Priority:", priority)


# TAB 2: TRACK COMPLAINT

with tab2:

    st.header("Track Your Complaint")

    complaint_id = st.number_input(
        "Enter your Complaint ID",
        min_value=1,
        step=1
    )

    if st.button("Track Complaint"):

        complaints = get_complaints()

        result = complaints[
            complaints["id"] == complaint_id
        ]

        if not result.empty:

            st.success("Complaint Found!")

            st.dataframe(
                result,
                use_container_width=True
            )

        else:

            st.error("No complaint found with this ID.")


# TAB 3: ADMIN DASHBOARD

with tab3:

    st.header("Admin Dashboard")

    complaints = get_complaints()

    if complaints.empty:

        st.info("No complaints have been submitted yet.")

    else:

        # METRICS

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Complaints",
            len(complaints)
        )

        col2.metric(
            "Pending",
            len(complaints[
                complaints["status"] == "Pending"
            ])
        )

        col3.metric(
            "Resolved",
            len(complaints[
                complaints["status"] == "Resolved"
            ])
        )

        st.divider()

        # COMPLAINT TABLE

        st.subheader("All Complaints")

        st.dataframe(
            complaints,
            use_container_width=True
        )

        # CATEGORY CHART

        st.subheader("Complaints by Category")

        category_data = complaints[
            "category"
        ].value_counts().reset_index()

        category_data.columns = [
            "Category",
            "Count"
        ]

        fig = px.bar(
            category_data,
            x="Category",
            y="Count",
            color="Category",
            title="Distribution of Civic Issues"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # PRIORITY CHART

        st.subheader("Complaints by Priority")

        priority_data = complaints[
            "priority"
        ].value_counts().reset_index()

        priority_data.columns = [
            "Priority",
            "Count"
        ]

        fig2 = px.pie(
            priority_data,
            names="Priority",
            values="Count",
            title="Priority Distribution"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

        # UPDATE STATUS

        st.subheader("Update Complaint Status")

        selected_id = st.selectbox(
            "Select Complaint ID",
            complaints["id"].tolist()
        )

        new_status = st.selectbox(
            "New Status",
            ["Pending", "In Progress", "Resolved"]
        )

        if st.button("Update Status"):

            update_status(
                selected_id,
                new_status
            )

            st.success("Complaint status updated!")

            st.rerun()
