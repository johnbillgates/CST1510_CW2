"""
pages/3_Manage.py - Week 11: add, edit and delete rows.
"""

from datetime import datetime

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record
from app_model.session import require_login

st.set_page_config(page_title="Manage", layout="wide")
require_login()

st.title("Manage the data")
conn = connect_database()

df = get_all_records(conn)
if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

columns = get_columns(conn)
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

add_tab, edit_tab, delete_tab = st.tabs(["Add a row", "Edit a value", "Delete a row"])

with add_tab:
    with st.form("add_form"):
        values = {}
        for column in columns:
            if column == "created_at":
                now_value = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                st.text_input(column, value=now_value, disabled=True)
                values[column] = now_value
            elif is_number[column]:
                values[column] = st.number_input(column, min_value=1, value=1, step=1, format="%d")
            else:
                values[column] = st.text_input(column)
        if st.form_submit_button("Add row"):
            missing = [column for column in columns if not is_number[column] and not str(values[column]).strip()]
            bad_number = [column for column in columns if is_number[column] and not float(values[column]).is_integer()]
            zero_number = [column for column in columns if is_number[column] and float(values[column]).is_integer() and int(values[column]) == 0]
            if missing:
                st.error(f"Fill in all fields: {', '.join(missing)}")
            elif bad_number:
                st.error(f"There is a decimal value in your input: {', '.join(bad_number)}")
            elif zero_number:
                st.error(f"0 is not allowed: {', '.join(zero_number)}")
            else:
                cleaned = {}
                for column in columns:
                    if column == "created_at":
                        cleaned[column] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    elif is_number[column]:
                        cleaned[column] = int(values[column])
                    else:
                        cleaned[column] = str(values[column]).strip()
                add_record(conn, cleaned)
                st.success("Row added.")

with edit_tab:
    row_id = st.number_input("row_id (shown on the Data page)", min_value=1, step=1, format="%d", key="edit_id")
    column = st.selectbox("Column to change", columns, key="edit_col")
    if column == "created_at":
        now_value = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.text_input("New value (laptop time)", value=now_value, disabled=True, key="edit_time")
        new_value = now_value
    elif is_number[column]:
        new_value = st.number_input("New value", min_value=1, value=1, step=1, format="%d", key="edit_number")
    else:
        new_value = st.text_input("New value", key="edit_text")
    if st.button("Save change"):
        if column == "created_at":
            new_value = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if not is_number[column] and not str(new_value).strip():
            st.error("Fill in a value.")
        elif is_number[column] and not float(new_value).is_integer():
            st.error("There is a decimal value in your input.")
        elif is_number[column] and int(new_value) == 0:
            st.error("0 is not allowed.")
        else:
            if is_number[column]:
                new_value = int(new_value)
            else:
                new_value = str(new_value).strip()
            if update_record(conn, int(row_id), column, new_value):
                st.success("Updated.")
            else:
                st.error("No row has that id.")

with delete_tab:
    delete_id = st.number_input("row_id of the row to delete", min_value=1, step=1, format="%d", key="delete_id")
    sure = st.checkbox("Yes, delete it for good")
    if st.button("Delete row", disabled=not sure):
        if delete_record(conn, int(delete_id)):
            st.success("Deleted.")
        else:
            st.error("No row has that id.")

conn.close()
