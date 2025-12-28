import streamlit as st
import pandas as pd
from functions import view_all_events

def query_page(conn, cursor):
    st.title("Write Your Own Query")
    query = st.text_area("Enter your SQL query:")
    if st.button("Execute"):
        try:
            cursor.execute(query)
            # Handle SELECT queries
            if query.strip().lower().startswith("select"):
                results = cursor.fetchall()  # Fetch all results
                st.write(results)
            else:
                conn.commit()  # Commit for non-SELECT queries
                st.success("Query executed successfully!")
        except Exception as e:
            st.error(f"Error: {e}")
