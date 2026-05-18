import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys

# =========================================================
# IMPORT BACKEND LOGIC
# =========================================================

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), ".")
    )
)

from src.multilevel_apriori import detect_pattern
from hierarchy.concept_hierarchy import hierarchy


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Multilevel Association Rule Mining",
    page_icon="🛒",
    layout="wide"
)


# =========================================================
# CUSTOM STYLING
# =========================================================

st.markdown(
    """
    <style>

    /* MAIN APP */
    .stApp {
        background: linear-gradient(to right, #141E30, #243B55);
    }

    /* MAIN TITLE */
    h1 {
        color: #00E5FF !important;
        font-size: 52px !important;
        font-weight: bold !important;
    }

    /* HEADINGS */
    h2, h3, h4 {
        color: white !important;
    }

    /* NORMAL TEXT */
    .stMarkdown,
    .stText,
    p,
    li {
        color: #F5F5F5 !important;
    }

    /* SIDEBAR */
    section[data-testid="stSidebar"] {
        background-color: #0B1320;
    }

    section[data-testid="stSidebar"] * {
        color: white !important;
    }

    /* BUTTONS */
    .stButton>button {
        background-color: #00E5FF;
        color: black !important;
        border-radius: 10px;
        font-size: 16px;
        font-weight: bold;
        border: none;
        padding: 10px 20px;
    }

    /* INPUT BOX */
    .stTextInput input {
        background-color: white !important;
        color: black !important;
        border-radius: 8px !important;
}

div[data-baseweb="select"] > div {
    background-color: #1E293B !important;
    color: white !important;
}

ul[role="listbox"] {
    background-color: #1E293B !important;
}

ul[role="listbox"] li {
    background-color: #1E293B !important;
    color: white !important;
}

ul[role="listbox"] li:hover {
    background-color: #00E5FF !important;
    color: black !important;
}
    /* DATAFRAME */
    .stDataFrame {
        background-color: white;
    }

    /* METRIC BOXES */
    [data-testid="metric-container"] {
        background-color: rgba(255,255,255,0.08);
        border-radius: 12px;
        padding: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True
)
# =========================================================
# HEADER
# =========================================================

st.title("🛒 Multilevel Association Rule Mining System")

st.markdown(
    """
    ### Intelligent Shopping Pattern Discovery Using Concept Hierarchies

    This system performs:
    - 🔍 Multilevel Association Rule Mining
    - 🧠 Concept Hierarchy Expansion
    - 📊 Rule Visualization
    - 🧪 Transaction Pattern Detection
    """
)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("⚙️ Navigation")

page = st.sidebar.radio(
    "Select Section",
    [
        "🏠 Dashboard",
        "📊 Rule Mining",
        "🧪 Transaction Analyzer",
        "📈 Analytics"
    ]
)


# =========================================================
# DASHBOARD PAGE
# =========================================================

if page == "🏠 Dashboard":

    st.subheader("📌 Project Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class='metric-box'>
                <h2>3</h2>
                <p>Mining Levels</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class='metric-box'>
                <h2>40+</h2>
                <p>Hierarchy Items</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class='metric-box'>
                <h2>AI</h2>
                <p>Pattern Detection</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.image(
        "https://images.unsplash.com/photo-1556740749-887f6717d7e4",
        caption="Retail Analytics & Association Mining",
        use_container_width=True
    )


# =========================================================
# RULE MINING PAGE
# =========================================================

elif page == "📊 Rule Mining":

    st.subheader("📊 Association Rule Explorer")

    level = st.selectbox(
        "Select Mining Level",
        ["high", "medium", "low"]
    )

    file_path = f"outputs/rules_{level}.csv"

    if os.path.exists(file_path):

        rules = pd.read_csv(file_path)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Rules", len(rules))

        with col2:
            avg_conf = round(rules['confidence'].mean(), 2)
            st.metric("Average Confidence", avg_conf)

        with col3:
            avg_lift = round(rules['lift'].mean(), 2)
            st.metric("Average Lift", avg_lift)

        search = st.text_input("🔍 Search Rules")

        if search:
            rules = rules[
                rules.astype(str)
                .apply(lambda x: x.str.contains(search, case=False))
                .any(axis=1)
            ]

        st.dataframe(rules, use_container_width=True)

        st.download_button(
            "⬇️ Download Rules CSV",
            rules.to_csv(index=False),
            file_name=f"rules_{level}.csv",
            mime="text/csv"
        )

    else:
        st.warning("⚠️ Rule file not found. Run backend first.")


# =========================================================
# TRANSACTION ANALYZER PAGE
# =========================================================

elif page == "🧪 Transaction Analyzer":

    st.subheader("🧪 Analyze Shopping Transaction")

    user_input = st.text_input(
        "Enter items separated by commas",
        "whole milk,bread,coffee"
    )

    if st.button("🚀 Analyze Transaction"):

        items = [
            item.strip().lower()
            for item in user_input.split(",")
        ]

        st.write("### 🛒 Processed Items")
        st.write(items)

        result = detect_pattern(items, hierarchy)

        if "Strong" in result:
            st.success(result)

        elif "Preference" in result:
            st.info(result)

        else:
            st.warning(result)


# =========================================================
# ANALYTICS PAGE
# =========================================================

elif page == "📈 Analytics":

    st.subheader("📈 Confidence Analytics")

    level = st.selectbox(
        "Select Level for Analytics",
        ["high", "medium", "low"]
    )

    file_path = f"outputs/rules_{level}.csv"

    if os.path.exists(file_path):

        rules = pd.read_csv(file_path)

        fig, ax = plt.subplots(figsize=(8, 4))

        ax.hist(rules["confidence"], bins=10)

        ax.set_title("Confidence Distribution")
        ax.set_xlabel("Confidence")
        ax.set_ylabel("Frequency")

        st.pyplot(fig)

        fig2, ax2 = plt.subplots(figsize=(8, 4))

        ax2.plot(rules["lift"])

        ax2.set_title("Lift Trend")
        ax2.set_xlabel("Rule Index")
        ax2.set_ylabel("Lift")

        st.pyplot(fig2)

    else:
        st.warning("⚠️ Analytics unavailable. Rule file missing.")


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    """
    <center>
    <h4>🚀 Multilevel Association Rule Mining Project</h4>
    <p>Developed using Streamlit, Pandas & MLXtend</p>
    </center>
    """,
    unsafe_allow_html=True
)