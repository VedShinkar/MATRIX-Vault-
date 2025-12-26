import streamlit as st

class VaultAuth:
    def __init__(self):
        if "logged_in" not in st.session_state:
            st.session_state.logged_in = False
            st.session_state.student_id = None
            st.session_state.role = None

    # -------------------------
    # PROPERTIES
    # -------------------------
    @property
    def logged_in(self):
        return st.session_state.logged_in

    @property
    def student_id(self):
        return st.session_state.student_id

    @property
    def role(self):
        return st.session_state.role

    # -------------------------
    # AUTH METHODS
    # -------------------------
    def login(self, student_id, role):
        st.session_state.logged_in = True
        st.session_state.student_id = student_id
        st.session_state.role = role

        # Reset vault progression on login
        st.session_state.current_level = 1
        st.session_state.intro_seen = False
        st.session_state.opening_seen = True

    def logout(self):
        st.session_state.logged_in = False
        st.session_state.student_id = None
        st.session_state.role = None

        st.session_state.current_level = 1
        st.session_state.intro_seen = False
        st.session_state.opening_seen = False
