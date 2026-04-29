import streamlit as st

# Simple demo users
USERS = {
    "admin": "admin123",
    "user": "user123"
}

def login():
    st.sidebar.title("🔐 Login")

    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")

    if st.sidebar.button("Login"):
        if username in USERS and USERS[username] == password:
            st.session_state["logged_in"] = True
            st.session_state["user"] = username
        else:
            st.sidebar.error("Invalid credentials")

    return st.session_state.get("logged_in", False)