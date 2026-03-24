# import streamlit as st
# import sqlite3
# import time

# def taking_details_and_save_in_db():

#     conn = sqlite3.connect("testing.db")
#     cursor = conn.cursor()

#     sql = """CREATE TABLE IF NOT EXISTS USER_DETAILS (
#         NAME TEXT(20),
#         AGE INTEGER(2),
#         HOBBY TEXT(20),
#         GENDER CHAR(1)
#     )"""
#     cursor.execute(sql)
#     print("Table is created succrssfully .............")
#     conn.commit()
#     conn.close()
# taking_details_and_save_in_db()
import streamlit as st
import sqlite3

# --- 1. Database Functions ---
def init_db():
    """Initializes the database and creates the table if it doesn't exist."""
    conn = sqlite3.connect("testing.db")
    cursor = conn.cursor()
    sql = """CREATE TABLE IF NOT EXISTS USER_DETAILS (
        NAME TEXT(20),
        AGE INTEGER(2),
        HOBBY TEXT(20),
        GENDER TEXT(1)
    )"""
    cursor.execute(sql)
    conn.commit()
    conn.close()

def save_to_db(name, age, hobby, gender):
    """Inserts a new record into the database."""
    conn = sqlite3.connect("testing.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO USER_DETAILS (NAME, AGE, HOBBY, GENDER) VALUES (?, ?, ?, ?)", 
                   (name, age, hobby, gender))
    conn.commit()
    conn.close()

# --- 2. Streamlit UI Logic ---
st.set_page_config(page_title="User Details Entry", page_icon="📝")
st.title("User Information System")

# Initialize the database table
init_db()

# Create input form
with st.form("user_form", clear_on_submit=True):
    st.subheader("Enter Details Below")
    
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=1, max_value=100, step=1)
    
    with col2:
        hobby = st.text_input("Hobby")
        gender = st.selectbox("Gender", options=["M", "F", "O"])

    submit_button = st.form_submit_button("Save Details")

# Handling form submission
if submit_button:
    if name and hobby:
        save_to_db(name, age, hobby, gender)
        st.success(f"✅ Data for {name} saved successfully!")
    else:
        st.warning("⚠️ Please fill in all fields before saving.")