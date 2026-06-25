import streamlit as st


def apply_theme():
    st.markdown(
        """
        <style>
        .hero {
            padding: 3rem;
            border-radius: 24px;
            background: linear-gradient(135deg, #10b981, #06b6d4);
            color: white;
            margin-bottom: 2rem;
        }

        .hero h1 {
            font-size: 3rem;
            font-weight: 800;
            margin-bottom: 0.75rem;
        }

        .hero p {
            font-size: 1.15rem;
            line-height: 1.6;
            max-width: 900px;
        }

        .custom-card {
            padding: 1.5rem;
            border-radius: 18px;
            border: 1px solid rgba(120, 120, 120, 0.25);
            background: var(--secondary-background-color);
            min-height: 160px;
        }

        .custom-card h3 {
            margin-bottom: 0.75rem;
            color: var(--text-color);
        }

        .custom-card p {
            color: var(--text-color);
            opacity: 0.75;
            line-height: 1.5;
        }

        .section-title {
            font-size: 1.6rem;
            font-weight: 700;
            margin-top: 2rem;
            margin-bottom: 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True
    )