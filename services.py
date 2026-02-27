# main.py
import streamlit as st
import data
import services
import random

# --- PAGE CONFIG ---
st.set_page_config(page_title="VIP Concierge AI", page_icon="✈️", layout="wide")

# --- PREMIUM STYLING ---
st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: #FFFFFF; }
    .stButton>button { width: 100%; border-radius: 8px; background-color: #F59E0B; color: black; font-weight: bold; }
    .stMetric { background-color: #1a1c23; padding: 15px; border-radius: 12px; border: 1px solid #3e4249; }
    .vip-card { background-color: #1a1c23; padding: 20px; border-radius: 12px; border: 1px solid #3e4249; margin-bottom: 20px; }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATE ---
if 'vip_db' not in st.session_state:
    st.session_state.vip_db = data.INITIAL_VIPS.copy()
if 'logs' not in st.session_state:
    st.session_state.logs = []
if 'tasks' not in st.session_state:
    st.session_state.tasks = {"Baggage": "⚪ Pending", "Transport": "⚪ Pending", "Lounge": "⚪ Pending"}

# --- SIDEBAR: REGISTRATION FORM ---
with st.sidebar:
    st.title("🛡️ Agent Control")
    
    # FIX: Using st.form so it doesn't refresh while you type
    st.subheader("➕ Register New VIP")
    with st.form("registration_form", clear_on_submit=True):
        new_name = st.text_input("Traveler Name")
        new_tier = st.selectbox("Service Tier", ["Diamond", "Platinum", "Gold"])
        new_flight = st.text_input("Flight Number")
        submit_button = st.form_submit_button("Add to System")
        
        if submit_button:
            if new_name and new_flight:
                new_id = f"VIP-{random.randint(100, 999)}"
                st.session_state.vip_db[new_id] = {
                    "name": new_name, "tier": new_tier, 
                    "flight": new_flight, "gate": "TBD", "eta": "Arrival Pending"
                }
                st.success(f"Registered {new_name}!")
                # Force update of the selection box below
                st.rerun() 
            else:
                st.error("Missing Info!")

    st.markdown("---")
    selected_id = st.selectbox("Select Active Traveler", list(st.session_state.vip_db.keys()))
    vip = st.session_state.vip_db[selected_id]
    
    st.markdown(f"""
    <div class='vip-card'>
        <strong>Guest:</strong> {vip['name']}<br>
        <strong>Tier:</strong> {vip['tier']}<br>
        <strong>Flight:</strong> {vip['flight']}
    </div>
    """, unsafe_allow_html=True)

# --- MAIN DASHBOARD ---
st.title("✈️ Airport VIP Concierge Agent")
st.write(f"Managing Services for: **{vip['name']}**")

col1, col2 = st.columns([2, 1])

with col1:
    if st.button("⚡ Execute Orchestration"):
        st.session_state.logs = []
        protocol_steps = services.orchestrate_vip_arrival(selected_id)
        
        progress_bar = st.progress(0)
        for i, step in enumerate(protocol_steps):
            with st.status(step['msg']):
                services.api_call_simulation()
                st.session_state.logs.insert(0, f"✅ {step['done']}")
                
                # Real-time status updates
                if "Baggage" in step['msg']: st.session_state.tasks["Baggage"] = "🟢 Secured"
                if "Transport" in step['msg']: st.session_state.tasks["Transport"] = "🟢 At Gate"
                if "Lounge" in step['msg']: st.session_state.tasks["Lounge"] = "🟢 Ready"
                
                progress_bar.progress((i + 1) / len(protocol_steps))
        st.balloons()

    st.markdown("### 📜 Real-Time Status Tracking")
    for log in st.session_state.logs:
        st.info(log)

with col2:
    st.subheader("System Health")
    for service, status in st.session_state.tasks.items():
        st.metric(label=service, value=status)