import streamlit as st

st.set_page_config(
    page_title="English Word Challenge",
    page_icon="💬",
    layout="centered"
)

# Simple styling
st.markdown("""
<style>
    .main {
        max-width: 760px;
        margin: auto;
    }
    .hero {
        padding: 28px;
        border-radius: 18px;
        background: linear-gradient(135deg, #eef2ff, #f5f3ff);
        text-align: center;
        margin-bottom: 22px;
    }
    .hero h1 {
        color: #312e81;
        margin-bottom: 8px;
    }
    .hero p {
        color: #4b5563;
        margin: 0;
    }
    div.stButton > button {
        width: 100%;
        border-radius: 10px;
        min-height: 46px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

if "finished" not in st.session_state:
    st.session_state.finished = False
if "attempts" not in st.session_state:
    st.session_state.attempts = 0
if "message" not in st.session_state:
    st.session_state.message = ""

st.markdown("""
<div class="hero">
    <h1>💬 English Word Challenge</h1>
    <p>Enter an English word to complete the challenge.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("### Your challenge")
st.write("សូមដាក់ពាក្យមួយម៉ាត់អោយសមនឹងលោកជំទាវសៀវម៉ី:")

if not st.session_state.finished:
    with st.form("word_challenge", clear_on_submit=True):
        answer = st.text_input("Type one English word", placeholder="Enter your word...")
        submitted = st.form_submit_button("Submit answer")

    if submitted:
        st.session_state.attempts += 1
        if answer.strip().casefold() in {"lazy", "fat"}:
            st.session_state.finished = True
            st.session_state.message = "អ្នកពិតជាឆ្លាតណាស់"
            st.rerun()
        elif not answer.strip():
            st.warning("Please enter a word first.")
        else:
            st.error("សូមព្យាយាមម្តងទៀត")

else:
    st.success(st.session_state.message)
    st.balloons()
    st.write(f"Challenge completed in {st.session_state.attempts} attempt(s).")
    if st.button("Play again"):
        st.session_state.finished = False
        st.session_state.attempts = 0
        st.session_state.message = ""
        st.rerun()

st.caption("A small Python project built with Streamlit.")
