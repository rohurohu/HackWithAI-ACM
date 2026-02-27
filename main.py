import streamlit as st
import time
import random

# --- AESTHETICS ---
st.set_page_config(page_title="VIP Concierge", page_icon="✈️", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: #FFFFFF; }
    .stButton>button { width: 100%; border-radius: 8px; background-color: #F59E0B; color: black; font-weight: bold; }
    .stMetric { background-color: #1a1c23; padding: 15px; border-radius: 12px; border: 1px solid #3e4249; }
    .vip-card { background-color: #1a1c23; padding: 20px; border-radius: 12px; border: 1px solid #F59E0B; }
    </style>
    """, unsafe_allow_html=True)

# --- STATE MANAGEMENT (Requirement: VIP Profile Management) ---
if 'vip_db' not in st.session_state:
    st.session_state.vip_db = {
        "VIP-001": {"name": "Elena Rostova", "tier": "Platinum", "flight": "BA-112"},
    }
if 'logs' not in st.session_state: st.session_state.logs = []
if 'tasks' not in st.session_state: 
    st.session_state.tasks = {"Baggage": "⚪ Pending", "Transport": "⚪ Pending", "Lounge": "⚪ Pending"}

# --- SIDEBAR: INPUT HANDLING ---
with st.sidebar:
    st.title("🛡️ VIP Control")
    
    # Form prevents connection drops during typing
    with st.form("add_vip", clear_on_submit=True):
        st.subheader("Register New Traveler")
        new_name = st.text_input("Full Name")
        new_flight = st.text_input("Flight Number")
        if st.form_submit_button("Register & Activate"):
            if new_name and new_flight:
                new_id = f"VIP-{random.randint(100, 999)}"
                st.session_state.vip_db[new_id] = {"name": new_name, "tier": "Gold", "flight": new_flight}
                st.success(f"Registered {new_name}")
                st.rerun()

    st.markdown("---")
    selected_id = st.selectbox("Select Active VIP", list(st.session_state.vip_db.keys()))
    vip = st.session_state.vip_db[selected_id]
    
    st.markdown(f"<div class='vip-card'><strong>Guest:</strong> {vip['name']}<br><strong>Flight:</strong> {vip['flight']}</div>", unsafe_allow_html=True)

# --- MAIN: ORCHESTRATION (Requirement: Multi-service API orchestration) ---
st.title("✈️ Airport VIP Concierge Agent")
st.write(f"System Status: **Monitoring {vip['name']}**")

col1, col2 = st.columns([2, 1])

with col1:
    if st.button("⚡ Start Service Orchestration"):
        st.session_state.logs = [] # Clear logs
        workflow = [
            ("🧳 Baggage", "Bags routed to VIP exit"),
            ("🚗 Transport", "Private Chauffeur dispatched"),
            ("🥂 Lounge", "First-Class Suite secured")
        ]
        
        progress_bar = st.progress(0)
        for i, (name, done_msg) in enumerate(workflow):
            with st.status(f"Coordinating {name} API...", expanded=True):
                time.sleep(1.5) # Simulating API Orchestration
                st.session_state.logs.insert(0, f"✅ {done_msg}")
                st.session_state.tasks[name.split()[1]] = "🟢 Ready"
                progress_bar.progress((i + 1) / len(workflow))
        st.balloons()

    st.subheader("📜 Real-Time Status Tracking")
    for log in st.session_state.logs:
        st.info(log)

with col2:
    st.subheader("Service Health")
    for service, status in st.session_state.tasks.items():
        st.metric(label=service, value=status)