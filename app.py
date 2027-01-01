
import streamlit as st
import csv
import re

from database import (
    create_table,
    add_customer,
    get_customers,
    search_customer,
    update_customer,
    delete_customer,
    create_interactions_table,
    add_interaction,
    get_interactions,
    delete_interaction
)


# PAGE CONFIGURATION
st.set_page_config(
    page_title="My CRM System",
    page_icon="👥",
    layout="wide"
)

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #fff5f8;
    color: #49323d;
}

/* Headings */
h1, h2, h3, p, label {
    color: #713b52 !important;
}

/* Normal text */
.stMarkdown, .stCaption {
    color: #49323d !important;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea {
    background-color: #ffffff !important;
    color: #49323d !important;
    border: 1px solid #e8b5c6 !important;
    border-radius: 8px;
}
/* ALL BUTTONS */
.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    background-color: #df91ad !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 10px 22px !important;
    font-weight: 600 !important;
}

/* BUTTON HOVER */
.stButton > button:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #c96f91 !important;
    color: white !important;
    border: none !important;
}

/* Statistics cards */
[data-testid="stMetric"] {
    background-color: #ffffff;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #f0cfda;
}

[data-testid="stMetric"] label,
[data-testid="stMetricValue"] {
    color: #713b52 !important;
}

/* Forms and containers */
[data-testid="stForm"] {
    background-color: #fffafd;
    border: 1px solid #efcbd8;
    border-radius: 12px;
    padding: 20px;
}

/* Add Customer form button */
[data-testid="stFormSubmitButton"] button {
    background-color: #df91ad !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 10px 22px !important;
    font-weight: 600 !important;
}

[data-testid="stFormSubmitButton"] button:hover {
    background-color: #c96f91 !important;
    color: white !important;
}

</style>
""", unsafe_allow_html=True)


# DATABASE
create_table()
create_interactions_table()

# DASHBOARD HEADER
st.title("Customer Relationship Management")
st.write("Manage your customers and business relationships.")

st.divider()

# CUSTOMER DATA
customers = get_customers()

# STATISTICS
total_customers = len(customers)

companies = set(
    customer[4]
    for customer in customers
    if customer[4]
)

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Customers", total_customers)

with col2:
    st.metric("Total Companies", len(companies))

st.divider()

# ADD CUSTOMER
st.subheader("Add New Customer")

with st.form("customer_form", clear_on_submit=True):

    name = st.text_input("Customer Name")
    email = st.text_input("Email Address")
    phone = st.text_input("Phone Number")
    company = st.text_input("Company Name")

    submit = st.form_submit_button("Add Customer")

    if submit:

        if not name or not email:
            st.warning("Name and email are required.")

        elif not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
            st.warning("Please enter a valid email address.")

        else:
            add_customer(name, email, phone, company)

            st.success("Customer added successfully!")

            st.rerun()


# REGISTERED CUSTOMERS
st.subheader("Registered Customers")

# SEARCH CUSTOMERS
search_term = st.text_input(
    "Search Customers",
    placeholder="Search by name, email or company..."
)

if search_term:

    displayed_customers = search_customer(search_term)

else:

    displayed_customers = get_customers()

# DISPLAY RESULTS

if displayed_customers:

    st.write(f"Found {len(displayed_customers)} customer(s)")

    customer_table = []

    for customer in displayed_customers:

        customer_table.append({
            "ID": customer[0],
            "Customer Name": customer[1],
            "Email": customer[2],
            "Phone Number": customer[3] or "Not provided",
            "Company": customer[4] or "Not provided"
        })

    st.dataframe(
        customer_table,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No customers found.")




# CUSTOMER MANAGEMENT
st.divider()

st.subheader("Manage Customer Information")

all_customers = get_customers()

if all_customers:

    selected_customer = st.selectbox(
        "Select a customer to manage",
        all_customers,
        format_func=lambda customer: f"{customer[0]} - {customer[1]}"
    )

    st.write("### Edit Customer Details")

    with st.form("edit_customer_form"):

        new_name = st.text_input(
            "Customer Name",
            value=selected_customer[1]
        )

        new_email = st.text_input(
            "Email Address",
            value=selected_customer[2]
        )

        new_phone = st.text_input(
            "Phone Number",
            value=selected_customer[3] or ""
        )

        new_company = st.text_input(
            "Company Name",
            value=selected_customer[4] or ""
        )

        update_button = st.form_submit_button("Update Customer")

        if update_button:

            if new_name.strip() and new_email.strip():

                update_customer(
                    selected_customer[0],
                    new_name,
                    new_email,
                    new_phone,
                    new_company
                )

                st.success("Customer information updated!")
                st.rerun()

            else:

                st.error("Name and email are required.")

    st.divider()

    # DELETE CUSTOMER
    st.write("### Delete Customer")

    confirm_delete = st.checkbox(
        "I confirm that I want to delete this customer."
    )

    if st.button("Delete Customer", type="secondary"):

        if confirm_delete:

            delete_customer(selected_customer[0])

            st.success("Customer deleted successfully!")
            st.rerun()

        else:

            st.warning("Please confirm before deleting.")

else:

    st.info("There are no customers to manage.")




# CUSTOMER INTERACTIONS

st.divider()

st.header("Customer Interactions")

customers = get_customers()

if customers:

    customer_options = {
        f"{customer[1]} (ID: {customer[0]})": customer[0]
        for customer in customers
    }

    selected_customer = st.selectbox(
        "Select Customer",
        list(customer_options.keys())
    )

    customer_id = customer_options[selected_customer]

    st.subheader("Log New Interaction")

    with st.form("interaction_form"):

        interaction_type = st.selectbox(
            "Interaction Type",
            ["Phone Call", "Email", "Meeting"]
        )

        description = st.text_area(
            "Interaction Description"
        )

        submit_interaction = st.form_submit_button(
            "Save Interaction"
        )

        if submit_interaction:

            if description.strip():

                add_interaction(
                    customer_id,
                    interaction_type,
                    description
                )

                st.success("Interaction saved successfully!")

            else:
                st.warning("Please enter a description.")

    st.subheader("Interaction History")

    interactions = get_interactions(customer_id)


    if interactions:

        for interaction in interactions:

            st.write(f"**Type:** {interaction[2]}")
            st.write(f"**Description:** {interaction[3]}")
            st.write(f"**Date:** {interaction[4]}")

            if st.button("Delete Interaction", key=f"delete_{interaction[0]}"):

                delete_interaction(interaction[0])

                st.success("Interaction deleted successfully!")
                st.rerun()

            st.divider()

    else:
        st.info("No interactions recorded for this customer yet.")

# EXPORT CUSTOMERS TO CSV

st.divider()

st.header("Export Customer Records")

customers = get_customers()

if customers:

    csv_data = "ID,Name,Email,Phone,Company,Created At\n"

    for customer in customers:
        csv_data += ",".join(
            '"' + str(value or "").replace('"', '""') + '"'
            for value in customer
        ) + "\n"

    st.download_button(
        label="Download Customers as CSV",
        data=csv_data,
        file_name="customer_records.csv",
        mime="text/csv"
    )

else:
    st.info("No customer records available to export.")