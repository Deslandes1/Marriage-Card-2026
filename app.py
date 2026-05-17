import streamlit as st

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Romeo & Juliet - Marriage Invitation",
    page_icon="💒",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ---------- CUSTOM CSS FOR ELEGANT CARD ----------
st.markdown(
    """
    <style>
    /* Full page background */
    .stApp {
        background: linear-gradient(135deg, #fef3e2, #ffe6cc);
    }
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Card container */
    .card {
        background: #fffaf5;
        border-radius: 60px;
        padding: 2.5rem 2rem;
        margin: 2rem auto;
        max-width: 650px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.15);
        text-align: center;
        border: 2px solid #ffb347;
        font-family: 'Georgia', serif;
    }
    /* Floral decoration */
    .floral {
        font-size: 2.5rem;
        letter-spacing: 10px;
        color: #d44c2f;
    }
    /* Title */
    .names {
        font-size: 3.5rem;
        font-weight: bold;
        color: #b22222;
        margin: 0.5rem 0;
        text-shadow: 2px 2px 0 #ffd966;
    }
    .ampersand {
        font-size: 2.5rem;
        font-weight: normal;
        color: #e67e22;
    }
    /* Details */
    .detail {
        font-size: 1.4rem;
        margin: 0.7rem 0;
        color: #4a2c2c;
    }
    .date {
        font-size: 1.8rem;
        font-weight: bold;
        color: #c0392b;
        margin: 1rem 0;
    }
    .location {
        font-size: 1.3rem;
        color: #2c3e50;
        font-style: italic;
    }
    .time {
        font-size: 1.5rem;
        font-weight: bold;
        color: #8e44ad;
        margin-top: 0.5rem;
    }
    .footer {
        margin-top: 2rem;
        font-size: 1rem;
        color: #7f8c8d;
        border-top: 1px solid #ffb347;
        padding-top: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- MAIN CARD ----------
def main():
    st.markdown(
        f"""
        <div class="card">
            <div class="floral">🌹🌿💍🌿🌹</div>
            <div class="names">Romeo <span class="ampersand">&</span> Juliet</div>
            <div class="floral">💕</div>
            <div class="date">Saturday, May 18, 2026</div>
            <div class="time">⏰ 4:00 PM ⏰</div>
            <div class="location">📍 Saint-Gerard Church, Port-au-Prince, Haiti</div>
            <div class="detail">Together with our families, we invite you to celebrate our wedding.</div>
            <div class="detail">Reception to follow at the same venue.</div>
            <div class="footer">“Love never fails.” – 1 Corinthians 13:8</div>
            <div class="floral" style="margin-top:1rem;">🌹🤵👰🌹</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Optional: Add a button to download as PDF? Not needed for basic version.
    # But we can add a simple note
    st.caption("✨ We joyfully await your presence ✨")

if __name__ == "__main__":
    main()
