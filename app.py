import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="ATLAS AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "language" not in st.session_state:
    st.session_state.language = "বাংলা"

with st.sidebar:
    st.title("🤖 ATLAS AI")
    st.caption("Trading Intelligence • Paper / Education mode")
    st.session_state.language = st.selectbox(
        "Language / ভাষা",
        ["বাংলা", "English"],
        index=0 if st.session_state.language == "বাংলা" else 1,
    )
    st.divider()
    page = st.radio(
        "নেভিগেশন" if st.session_state.language == "বাংলা" else "Navigation",
        ["হোম", "AI Chat", "Market Watch", "Trading Journal", "Settings"]
        if st.session_state.language == "বাংলা"
        else ["Home", "AI Chat", "Market Watch", "Trading Journal", "Settings"],
    )

bn = st.session_state.language == "বাংলা"

st.title("🤖 ATLAS AI")
st.subheader(
    "তোমার ব্যক্তিগত Trading Research Assistant"
    if bn else "Your personal trading research assistant"
)
st.info(
    "এটি প্রাথমিক Demo। এখনো Live Market Data বা AI API যুক্ত করা হয়নি। "
    "শুধু শেখা, গবেষণা ও Paper Trading-এর জন্য।"
    if bn else
    "This is an initial demo. Live market data and the AI API are not connected yet. "
    "For learning, research, and paper trading only."
)

if page in ["হোম", "Home"]:
    c1, c2, c3 = st.columns(3)
    c1.metric("System", "Starter")
    c2.metric("Market feed", "Not connected")
    c3.metric("Mode", "Paper only")
    st.markdown("### " + ("শুরু করার ধাপ" if bn else "Getting started"))
    st.write(
        "১. AI Chat-এ প্রশ্ন লিখে interface পরীক্ষা করো।\n\n"
        "২. Market Watch-এ পরে data feed যুক্ত করব।\n\n"
        "৩. Trading Journal-এ demo trade-এর নোট রাখব।"
        if bn else
        "1. Test the interface in AI Chat.\n\n"
        "2. We will connect a market data feed to Market Watch later.\n\n"
        "3. Record demo-trade notes in Trading Journal."
    )
    st.caption("Updated: " + datetime.now().strftime("%Y-%m-%d %H:%M"))

elif page in ["AI Chat", "AI Chat"]:
    st.markdown("### " + ("ATLAS-কে প্রশ্ন করো" if bn else "Ask ATLAS"))
    prompt = st.text_area(
        "তোমার প্রশ্ন" if bn else "Your question",
        placeholder="যেমন: BOS আর CHOCH-এর পার্থক্য কী?"
        if bn else "Example: What is the difference between BOS and CHOCH?",
    )
    if st.button("পাঠাও" if bn else "Send"):
        if prompt.strip():
            st.warning(
                "AI API এখনো যুক্ত হয়নি। পরের ধাপে নিরাপদ AI chat যুক্ত করব।"
                if bn else
                "The AI API is not connected yet. We will add the AI chat in the next step."
            )
            st.write("**তোমার প্রশ্ন / Your question:**", prompt)
        else:
            st.error("আগে প্রশ্ন লেখো।" if bn else "Please enter a question first.")

elif page in ["Market Watch", "Market Watch"]:
    st.markdown("### " + ("Market Watch" if bn else "Market Watch"))
    st.warning(
        "এখানে এখনো live price নেই। নির্ভরযোগ্য data source যুক্ত করার পরই দাম দেখানো হবে।"
        if bn else
        "No live prices are shown yet. Prices will appear only after a reliable data source is connected."
    )
    st.table(
        [
            {"Asset": "BTC", "Feed": "Not connected", "Mode": "Watch only"},
            {"Asset": "ETH", "Feed": "Not connected", "Mode": "Watch only"},
            {"Asset": "XAUUSD", "Feed": "Not connected", "Mode": "Watch only"},
        ]
    )

elif page in ["Trading Journal", "Trading Journal"]:
    st.markdown("### " + ("Paper Trading Journal" if bn else "Paper Trading Journal"))
    st.caption(
        "শুধু কাল্পনিক / Paper trade লিখবে। এখানে কোনো real order পাঠানো হয় না।"
        if bn else
        "Record simulated paper trades only. This app does not place real orders."
    )
    with st.form("journal_form"):
        asset = st.selectbox("Asset", ["BTC", "ETH", "XAUUSD"])
        setup = st.text_input("Setup / কারণ")
        outcome = st.selectbox("Outcome", ["Watching", "Win (paper)", "Loss (paper)", "No trade"])
        notes = st.text_area("Notes")
        submitted = st.form_submit_button("Save note" if not bn else "নোট সেভ করো")
    if submitted:
        st.success("এই starter version-এ নোট স্থায়ীভাবে সংরক্ষণ করা হচ্ছে না। Database পরের ধাপে যুক্ত হবে।")

else:
    st.markdown("### " + ("Settings" if not bn else "সেটিংস"))
    st.write(
        "পরবর্তী ধাপে ভাষা, timezone, watchlist এবং notification settings যোগ করা হবে।"
        if bn else
        "Language, timezone, watchlist, and notification settings will be added in a later step."
    )

st.divider()
st.caption("ATLAS AI • Educational research tool • No investment recommendations or live order execution")
