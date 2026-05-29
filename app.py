import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="Fieldwork Expense Tracker", layout="wide")
st.title("Fieldwork Expense Tracker (On-site & Virtual)")

# --------------------------
# App State Initialization
# --------------------------
EXPENSE_COLS = [
    "ID", "Date", "Location", "Project", "Engagement Type", "Category", "Description",
    "Vendor", "Payment Method", "Technician",
    # Travel
    "Travel Hours", "Distance", "Mileage Rate", "Mileage Reimb.", "Fuel Cost", "Toll Charges",
    # On-site Labor
    "On-site Hours", "On-site Rate", "On-site Cost",
    # Virtual Labor
    "Virtual Hours", "Virtual Rate", "Virtual Cost",
    # Items
    "Quantity", "Unit Cost", "Amount", "Tax",
    # Parts
    "Parts Subtotal",
    # Totals
    "Total", "Currency", "Receipt", "Notes"
]
PARTS_COLS = [
    "ID", "Date", "Project", "Location", "Technician",
    "Part Name", "SKU", "Quantity", "Unit Cost", "Line Cost",
    "Expense ID", "Notes"
]

def init_state():
    if "expenses" not in st.session_state:
        st.session_state.expenses = pd.DataFrame(columns=EXPENSE_COLS)
    if "parts" not in st.session_state:
        st.session_state.parts = pd.DataFrame(columns=PARTS_COLS)
    if "next_expense_id" not in st.session_state:
        st.session_state.next_expense_id = 1
    if "next_part_id" not in st.session_state:
        st.session_state.next_part_id = 1

init_state()

def new_expense_id():
    eid = st.session_state.next_expense_id
    st.session_state.next_expense_id += 1
    return eid

def new_part_id():
    pid = st.session_state.next_part_id
    st.session_state.next_part_id += 1
    return pid

# Helpers
CATEGORIES = ["Travel","Lodging","Meals","Transportation","Fuel","Tools/Parts","Permits/Fees","Communications","Misc"]
PAYMENT_METHODS = ["Cash","Card","Reimbursable"]
RECEIPT_CHOICES = ["Yes","No"]

tabs = st.tabs(["Expenses", "Parts Used", "Summary", "Export"])

# --------------------------
# Expenses Tab
# --------------------------
with tabs[0]:
    st.subheader("Add Expense")
    c1, c2, c3, c4 = st.columns(4)
    date_val = c1.date_input("Date", value=date.today())
    location = c2.text_input("Location/Site")
    project = c3.text_input("Project/Work Order")
    engagement = c4.selectbox("Engagement Type", ["On-site","Virtual"])

    c5, c6, c7, c8 = st.columns(4)
    category = c5.selectbox("Category", CATEGORIES)
    description = c6.text_input("Description")
    vendor = c7.text_input("Vendor")
    payment = c8.selectbox("Payment Method", PAYMENT_METHODS)

    tech = st.text_input("Person/Technician")

    st.markdown("Travel")
    t1, t2, t3, t4 = st.columns(4)
    travel_hours = t1.number_input("Travel Hours", min_value=0.0, step=0.5)
    distance = t2.number_input("Distance (mi/km)", min_value=0.0, step=0.1)
    mileage_rate = t3.number_input("Mileage Rate (per mi/km)", min_value=0.0, step=0.01, help="Choose a unit and keep it consistent")
    mileage_reimb = distance * mileage_rate
    t4.metric("Mileage Reimb.", f"{mileage_reimb:,.2f}")

    t5, t6 = st.columns(2)
    fuel_cost = t5.number_input("Fuel Cost", min_value=0.0, step=0.01)
    toll_charges = t6.number_input("Toll Charges", min_value=0.0, step=0.01)

    st.markdown("On-site Troubleshooting")
    o1, o2, o3 = st.columns(3)
    onsite_hours = o1.number_input("On-site Troubleshooting Hours", min_value=0.0, step=0.5)
    onsite_rate = o2.number_input("Hourly Rate (On-site)", min_value=0.0, step=1.0)
    onsite_cost = onsite_hours * onsite_rate
    o3.metric("On-site Labor Cost", f"{onsite_cost:,.2f}")

    st.markdown("Virtual Troubleshooting")
    v1, v2, v3 = st.columns(3)
    virtual_hours = v1.number_input("Virtual Hours", min_value=0.0, step=0.5)
    virtual_rate = v2.number_input("Hourly Rate (Virtual)", min_value=0.0, step=1.0)
    virtual_cost = virtual_hours * virtual_rate
    v3.metric("Virtual Labor Cost", f"{virtual_cost:,.2f}")

    st.markdown("General Purchases")
    g1, g2, g3 = st.columns(3)
    qty = g1.number_input("Quantity", min_value=0.0, step=1.0)
    unit_cost = g2.number_input("Unit Cost", min_value=0.0, step=0.01)
    amount = qty * unit_cost
    g3.metric("Amount", f"{amount:,.2f}")

    tax = st.number_input("Tax", min_value=0.0, step=0.01)
    parts_subtotal = st.number_input("Parts Subtotal (if linked)", min_value=0.0, step=0.01)

    c9, c10, c11 = st.columns(3)
    currency = c9.text_input("Currency", value="USD")
    receipt = c10.selectbox("Receipt?", RECEIPT_CHOICES)
    notes = c11.text_input("Notes")

    total = amount + tax + fuel_cost + toll_charges + mileage_reimb + onsite_cost + virtual_cost + parts_subtotal
    st.success(f"Total: {total:,.2f}")

    if st.button("Add Expense"):
        row = {
            "ID": new_expense_id(),
            "Date": pd.to_datetime(date_val),
            "Location": location,
            "Project": project,
            "Engagement Type": engagement,
            "Category": category,
            "Description": description,
            "Vendor": vendor,
            "Payment Method": payment,
            "Technician": tech,
            "Travel Hours": travel_hours,
            "Distance": distance,
            "Mileage Rate": mileage_rate,
            "Mileage Reimb.": mileage_reimb,
            "Fuel Cost": fuel_cost,
            "Toll Charges": toll_charges,
            "On-site Hours": onsite_hours,
            "On-site Rate": onsite_rate,
            "On-site Cost": onsite_cost,
            "Virtual Hours": virtual_hours,
            "Virtual Rate": virtual_rate,
            "Virtual Cost": virtual_cost,
            "Quantity": qty,
            "Unit Cost": unit_cost,
            "Amount": amount,
            "Tax": tax,
            "Parts Subtotal": parts_subtotal,
            "Total": total,
            "Currency": currency,
            "Receipt": receipt,
            "Notes": notes
        }
        st.session_state.expenses = pd.concat([st.session_state.expenses, pd.DataFrame([row])], ignore_index=True)
        st.success(f"Expense added (ID {row['ID']}).")

    st.markdown("Current Expenses")
    st.dataframe(st.session_state.expenses, use_container_width=True)

# --------------------------
# Parts Tab
# --------------------------
with tabs[1]:
    st.subheader("Add Part")
    p1, p2, p3, p4 = st.columns(4)
    p_date = p1.date_input("Date", value=date.today())
    p_project = p2.text_input("Project/Work Order")
    p_name = p3.text_input("Part Name")
    p_sku = p4.text_input("SKU")

    q1, q2, q3 = st.columns(3)
    p_qty = q1.number_input("Quantity", min_value=0.0, step=1.0)
    p_unit = q2.number_input("Unit Cost", min_value=0.0, step=0.01)
    p_cost = p_qty * p_unit
    q3.metric("Line Cost", f"{p_cost:,.2f}")

    p_expense_id = st.text_input("Link to Expense ID (optional)")
    p_loc = st.text_input("Location/Site (optional)")
    p_tech = st.text_input("Technician (optional)")
    p_notes = st.text_area("Notes (optional)", height=80)

    if st.button("Add Part"):
        prow = {
            "ID": new_part_id(),
            "Date": pd.to_datetime(p_date),
            "Project": p_project,
            "Location": p_loc,
            "Technician": p_tech,
            "Part Name": p_name,
            "SKU": p_sku,
            "Quantity": p_qty,
            "Unit Cost": p_unit,
            "Line Cost": p_cost,
            "Expense ID": p_expense_id.strip() if isinstance(p_expense_id, str) else "",
            "Notes": p_notes
        }
        st.session_state.parts = pd.concat([st.session_state.parts, pd.DataFrame([prow])], ignore_index=True)
        st.success(f"Part added (ID {prow['ID']}).")

    st.markdown("Current Parts")
    st.dataframe(st.session_state.parts, use_container_width=True)

# --------------------------
# Summary Tab
# --------------------------
with tabs[2]:
    st.subheader("Summary")

    exp = st.session_state.expenses.copy()
    parts = st.session_state.parts.copy()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Grand Total (Expenses)", f"{exp['Total'].sum():,.2f}" if not exp.empty else "0.00")
    c2.metric("On-site Hours", f"{exp['On-site Hours'].sum():,.1f}" if not exp.empty else "0.0")
    c3.metric("Virtual Hours", f"{exp['Virtual Hours'].sum():,.1f}" if not exp.empty else "0.0")
    c4.metric("Distance", f"{exp['Distance'].sum():,.1f}" if not exp.empty else "0.0")

    if not exp.empty:
        st.markdown("Breakdowns")
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.write("By Engagement Type")
            st.dataframe(exp.groupby("Engagement Type", dropna=False)["Total"].sum().reset_index())
            st.write("By Category")
            st.dataframe(exp.groupby("Category", dropna=False)["Total"].sum().reset_index())
        with col_b:
            st.write("By Technician")
            st.dataframe(exp.groupby("Technician", dropna=False)["Total"].sum().reset_index())
            st.write("By Project")
            st.dataframe(exp.groupby("Project", dropna=False)["Total"].sum().reset_index())
        with col_c:
            st.write("Travel")
            travel_df = pd.DataFrame({
                "Metric": ["Travel Hours","Fuel + Toll","Mileage Reimb."],
                "Value": [
                    exp["Travel Hours"].sum(),
                    (exp["Fuel Cost"] + exp["Toll Charges"]).sum(),
                    exp["Mileage Reimb."].sum()
                ]
            })
            st.dataframe(travel_df)
            st.write("Labor")
            labor_df = pd.DataFrame({
                "Metric": ["On-site Labor Cost","Virtual Labor Cost"],
                "Value": [exp["On-site Cost"].sum(), exp["Virtual Cost"].sum()]
            })
            st.dataframe(labor_df)

    if not parts.empty:
        st.markdown("Parts")
        c5, c6 = st.columns(2)
        c5.metric("Parts Spend", f"{parts['Line Cost'].sum():,.2f}")
        st.dataframe(parts, use_container_width=True)

# --------------------------
# Export Tab
# --------------------------
with tabs[3]:
    st.subheader("Export Data")
    if st.session_state.expenses.empty and st.session_state.parts.empty:
        st.info("No data to export yet.")
    else:
        with pd.ExcelWriter("export.xlsx", engine="openpyxl") as writer:
            st.session_state.expenses.to_excel(writer, index=False, sheet_name="Expenses")
            st.session_state.parts.to_excel(writer, index=False, sheet_name="Parts Used")
        with open("export.xlsx", "rb") as f:
            st.download_button(
                label="Download Excel (Expenses + Parts)",
                data=f,
                file_name="fieldwork_expenses.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
        st.caption("Tip: Keep mileage units consistent across entries (mi or km).")
