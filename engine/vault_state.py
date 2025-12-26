import streamlit as st
from engine.memory import VaultMemory
from engine.auth import VaultAuth


class VaultState:
    def __init__(self):
        # -------------------------
        # AUTH
        # -------------------------
        self.auth = VaultAuth()

        # -------------------------
        # SESSION FLAGS
        # -------------------------
        if "current_level" not in st.session_state:
            st.session_state.current_level = 1

        if "opening_seen" not in st.session_state:
            st.session_state.opening_seen = False

        if "intro_seen" not in st.session_state:
            st.session_state.intro_seen = False

        if "exam_mode" not in st.session_state:
            st.session_state.exam_mode = False

        # -------------------------
        # LEVEL PHASE CONTROL
        # -------------------------
        if "level_phase" not in st.session_state:
            st.session_state.level_phase = "challenge"
            # challenge → explanation → next level

        # -------------------------
        # MEMORY / ANALYTICS
        # -------------------------
        self.memory = VaultMemory()

    # -------------------------
    # PROPERTIES
    # -------------------------
    @property
    def current_level(self):
        return st.session_state.current_level

    @property
    def level_phase(self):
        return st.session_state.level_phase

    @property
    def opening_seen(self):
        return st.session_state.opening_seen

    @property
    def exam_mode(self):
        return st.session_state.exam_mode

    # -------------------------
    # STATE MODIFIERS
    # -------------------------
    def mark_opening_seen(self):
        st.session_state.opening_seen = True

    def enable_exam_mode(self):
        st.session_state.exam_mode = True

    def disable_exam_mode(self):
        st.session_state.exam_mode = False

    # -------------------------
    # LEVEL FLOW (CRITICAL)
    # -------------------------
    def advance(self):
        """
        Move to next level and reset phase
        """
        st.session_state.current_level += 1
        st.session_state.level_phase = "challenge"

    def show_explanation(self):
        """
        Lock current level and show explanation screen
        """
        st.session_state.level_phase = "explain"

    def reset_phase(self):
        """
        Used ONLY by concept slide 'Proceed' button
        """
        st.session_state.level_phase = "challenge"
