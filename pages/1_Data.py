import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records,get_columns,search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")
conn= connect_database()

try:
    df = get_all_records(conn)
except Exception:
    st.info("The Database hasnt got any data yet. Run 'python load_data.py into the terminal first.")
    st.stop()

# searching
left, right = st.columns([1, 2])
search_columns = left.selectbox("Search in the column", get_columns(conn))
search_text = right.text_input("Contains")

if search_text:
    df = search_records(conn, search_columns, search_text)
#filtering the repositories by the stars
minimum_stars = st.slider("Minimum stars", 0, 80000, 0)
df = df[df["stars"] >= minimum_stars]

#sorting
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)
conn.close()