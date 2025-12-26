import streamlit as st

def vault_style():
    """
    Injects Vault UI styles safely.
    Uses a session guard to prevent duplicate injection.
    """

    if st.session_state.get("_vault_style_loaded", False):
        return

    st.session_state["_vault_style_loaded"] = True

    st.markdown(
        """
        <style>
        /* ===============================
           ROOT CONTAINER (SAFE)
        =============================== */
        .vault-root {
            background-color: #0b0b0f;
            color: #f5f5f5;
            min-height: 100vh;
        }

        /* ===============================
           TABLET / PANEL
        =============================== */
        .tablet {
            background: rgba(20, 20, 30, 0.88);
            padding: 26px;
            border-radius: 14px;
            border: 1px solid rgba(255, 215, 0, 0.25);
            box-shadow: 0 0 22px rgba(255, 215, 0, 0.18);
            margin-bottom: 20px;
        }

        /* ===============================
           GLOWING TITLES
        =============================== */
        .glow {
            color: #FFD700;
            text-shadow:
                0 0 6px rgba(255, 215, 0, 0.7),
                0 0 14px rgba(255, 215, 0, 0.4);
        }

        /* ===============================
           FADE ANIMATIONS
        =============================== */
        .fade-in {
            animation: fadeIn 1.4s ease-in forwards;
        }

        .fade-out {
            animation: fadeOut 1.2s ease-out forwards;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(8px); }
            to   { opacity: 1; transform: translateY(0); }
        }

        @keyframes fadeOut {
            from { opacity: 1; transform: translateY(0); }
            to   { opacity: 0; transform: translateY(-6px); }
        }

        /* ===============================
           BUTTON POLISH
        =============================== */
        div.stButton > button {
            background-color: #121218 !important;
            color: #FFD700 !important;
            border: 1px solid #FFD700 !important;
            border-radius: 10px !important;
            padding: 8px 18px !important;
            font-weight: 600 !important;
        }

        div.stButton > button:hover {
            background-color: #FFD700 !important;
            color: #121218 !important;
        }

        </style>
        """,
        unsafe_allow_html=True
    )
