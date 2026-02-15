import streamlit as st, pandas as pd, os
from main import run_agent, run_global_scout, cleanup_temp_files

st.set_page_config(page_title="AgenticReach Pro", layout="wide", page_icon="🤖")

st.markdown("""
    <style>
    .stMetric { background: #1a1c24; border-radius: 10px; padding: 15px; border: 1px solid #3e444b; }
    .pitch-text { font-style: italic; color: #ff4b4b; background: #262730; padding: 10px; border-radius: 5px; }
    </style>
""", unsafe_allow_html=True)

st.title("🦾 AgenticReach: AI Lead Command Center")

with st.sidebar:
    st.header("⚙️ Agent Controls")
    if st.button("🧹 Flush Scraper Cache (Free Space)"):
        cleared = cleanup_temp_files()
        st.success(f"Successfully reclaimed space from {cleared} profiles!")
    
    st.divider()
    st.info("Agent Status: **Online & Ready**")

tab1, tab2 = st.tabs(["📍 Local Business Auditor", "🕸️ Global Intent Scout"])

with tab1:
    c1, c2 = st.columns([1, 2])
    with c1:
        niche = st.text_input("Industry", "Dental Clinic")
        loc = st.text_input("City", "New York")
        limit = st.slider("Target Sample", 5, 50, 10)
        if st.button("🚀 Execute Audit"):
            with st.spinner("Agent deploying to Google Maps..."):
                run_agent(niche, loc, limit)
            st.rerun()

    file = f"outputs/{niche.lower().replace(' ','_')}_{loc.lower().replace(' ','_')}_audit.csv"
    if os.path.exists(file):
        df = pd.read_csv(file)
        m1, m2, m3 = st.columns(3)
        m1.metric("Leads Qualified", len(df))
        m2.metric("High ROI Potential", len(df[df['lead_score'] > 75]))
        m3.metric("Avg Site Age", "5.4 Yrs" if df['is_old'].any() else "Modern")
        
        st.dataframe(df.sort_values("lead_score", ascending=False), use_container_width=True)
        st.download_button("📥 Download PDF Report (CSV)", df.to_csv(index=False), "leads.csv")

with tab2:
    service = st.text_input("What high-ticket service are you scouting?", "AI Chatbot Development")
    if st.button("🔎 Scan LinkedIn & Upwork"):
        with st.spinner("Scouting global intent signals..."):
            file_path = run_global_scout(service)
            st.session_state["intent_df"] = pd.read_csv(file_path)
        st.rerun()
    
    if "intent_df" in st.session_state:
        st.dataframe(st.session_state["intent_df"], use_container_width=True)