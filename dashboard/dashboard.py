import streamlit as st

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 🔐 AUTH SCREEN
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def login_screen():
    st.markdown("""
    <style>
    .stApp { background: radial-gradient(circle at 20% 20%, #1E293B, #020617) !important; }
    .stTextInput input { text-align: center; font-size: 14px !important; letter-spacing: 1px; }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; min-height:80vh;">
        <div style="width:360px; padding:32px; border-radius:16px; background:rgba(15,23,42,0.75);
                    border:1px solid rgba(148,163,184,0.15); backdrop-filter:blur(14px); text-align:center;
                    box-shadow:0 0 40px rgba(0,0,0,0.4);">
            <div style="font-size:34px;">⚡</div>
            <div style="font-size:22px; font-weight:800; color:#E2E8F0; margin-bottom:6px;">AI CORP</div>
            <div style="font-size:12px; color:#64748B; margin-bottom:22px;">Mission Control Access</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        password = st.text_input("პაროლი", type="password", key="password_input", label_visibility="collapsed", placeholder="Enter Password")
        login_clicked = st.button("🚀 Enter System", key="login_btn", use_container_width=True)

    if login_clicked:
        if password == st.secrets["APP_PASSWORD"]:
            st.session_state["authenticated"] = True
            st.rerun()
        else:
            st.session_state["auth_error"] = True

    if st.session_state.get("auth_error"):
        with col2:
            st.error("❌ Incorrect password")

    st.stop()


if "authenticated" not in st.session_state:
    login_screen()

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# იმპორტები
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
import pandas as pd
from supabase import create_client
import os
import requests
from dotenv import load_dotenv
import time
from datetime import datetime
import plotly.graph_objects as go

# --- კონფიგურაცია ---
st.set_page_config(
    page_title="AI Corp | Mission Control",
    layout="wide",
    page_icon="⚡",
    initial_sidebar_state="expanded"
)

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.abspath(os.path.join(current_dir, '..'))
load_dotenv(os.path.join(root_dir, '.env'))

try:
    supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))
except Exception as e:
    st.error(f"❌ Supabase კავშირის შეცდომა: {e}")

# ✅ უნივერსალური GitHub Action Trigger
def trigger_github_action(workflow_id):
    try:
        token = st.secrets["GITHUB_TOKEN"]
        url = f"https://api.github.com/repos/bingambini/AI_Corporation/actions/workflows/{workflow_id}/dispatches"
        headers = {"Authorization": f"token {token}", "Accept": "application/vnd.github.v3+json"}
        response = requests.post(url, headers=headers, json={"ref": "main"})
        return response.status_code
    except Exception as e:
        return f"Error: {e}"

# ✅ Worker და Router shortcut-ები
def trigger_github_worker():
    return trigger_github_action("worker.yml")

def trigger_github_router():
    return trigger_github_action("router.yml")

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# DARK THEME CSS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

* { font-family: 'Inter', sans-serif !important; }
.stApp { background: #0A0B0F !important; }
section[data-testid="stSidebar"] { background: #0D0E14 !important; border-right: 1px solid #1E2030; }
.main .block-container { padding: 1.5rem 2rem; max-width: 100%; }

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: #0A0B0F; }
::-webkit-scrollbar-thumb { background: #2D3748; border-radius: 4px; }

div[data-testid="stMetric"] {
    background: #0D0E14 !important;
    border: 1px solid #1E2030 !important;
    border-radius: 12px !important;
    padding: 18px !important;
}
[data-testid="stMetricValue"] { font-size: 26px !important; font-weight: 800 !important; color: #E2E8F0 !important; }
[data-testid="stMetricLabel"] { color: #64748B !important; font-size: 11px !important; text-transform: uppercase; letter-spacing: 1px; }
[data-testid="stMetricDelta"] { font-size: 12px !important; }

.dark-card {
    background: #0D0E14; border: 1px solid #1E2030;
    border-radius: 14px; padding: 20px; margin-bottom: 12px; transition: all 0.2s ease;
}
.dark-card:hover { border-color: #3B82F6; box-shadow: 0 0 20px rgba(59,130,246,0.08); }

.stat-card {
    background: #0D0E14; border: 1px solid #1E2030;
    border-radius: 12px; padding: 16px 20px; text-align: center;
}
.stat-label { font-size: 10px; color: #475569; text-transform: uppercase; letter-spacing: 1.5px; font-weight: 600; margin-bottom: 6px; }
.stat-value { font-size: 28px; font-weight: 800; color: #E2E8F0; line-height: 1; }
.stat-sub { font-size: 11px; color: #475569; margin-top: 4px; }

.pill { display: inline-block; padding: 3px 10px; border-radius: 20px; font-size: 10px; font-weight: 700; letter-spacing: 0.5px; text-transform: uppercase; }
.pill-active { background: rgba(34,197,94,0.1); color: #22C55E; border: 1px solid rgba(34,197,94,0.2); }
.pill-idle { background: rgba(100,116,139,0.1); color: #64748B; border: 1px solid rgba(100,116,139,0.2); }
.pill-sleeping { background: rgba(234,179,8,0.1); color: #EAB308; border: 1px solid rgba(234,179,8,0.2); }
.pill-working { background: rgba(59,130,246,0.1); color: #3B82F6; border: 1px solid rgba(59,130,246,0.2); }
.pill-completed { background: rgba(34,197,94,0.1); color: #22C55E; border: 1px solid rgba(34,197,94,0.2); }
.pill-content_ready { background: rgba(168,85,247,0.1); color: #A855F7; border: 1px solid rgba(168,85,247,0.2); }
.pill-routed { background: rgba(234,179,8,0.1); color: #EAB308; border: 1px solid rgba(234,179,8,0.2); }
.pill-failed { background: rgba(239,68,68,0.1); color: #EF4444; border: 1px solid rgba(239,68,68,0.2); }
.pill-initializing { background: rgba(168,85,247,0.1); color: #A855F7; border: 1px solid rgba(168,85,247,0.2); }
.pill-ready { background: rgba(34,197,94,0.1); color: #22C55E; border: 1px solid rgba(34,197,94,0.2); }
.pill-error { background: rgba(239,68,68,0.1); color: #EF4444; border: 1px solid rgba(239,68,68,0.2); }
.pill-busy { background: rgba(59,130,246,0.1); color: #3B82F6; border: 1px solid rgba(59,130,246,0.2); }

.mission-banner {
    display: flex; align-items: center; gap: 14px;
    padding: 16px 20px; border-radius: 12px; margin-bottom: 16px; border: 1px solid;
}
.mission-banner.working { background: rgba(59,130,246,0.05); border-color: rgba(59,130,246,0.3); }
.mission-banner.idle { background: rgba(34,197,94,0.05); border-color: rgba(34,197,94,0.3); }
.mission-banner.sleeping { background: rgba(234,179,8,0.05); border-color: rgba(234,179,8,0.3); }

.pulse-dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
.pulse-dot.working { background: #3B82F6; box-shadow: 0 0 8px #3B82F6; animation: pulse 2s infinite; }
.pulse-dot.idle { background: #22C55E; box-shadow: 0 0 8px #22C55E; }
.pulse-dot.sleeping { background: #EAB308; }
@keyframes pulse { 0%,100%{opacity:1;transform:scale(1)} 50%{opacity:0.4;transform:scale(0.8)} }

.banner-title { font-size: 14px; font-weight: 600; color: #E2E8F0; }
.banner-sub { font-size: 11px; color: #64748B; margin-top: 2px; }

.terminal {
    background: #060709; color: #94A3B8;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 11px; padding: 16px; border-radius: 10px;
    border: 1px solid #1E2030; line-height: 1.8;
    min-height: 220px; max-height: 320px; overflow-y: auto; white-space: pre-wrap;
}
.t-ok { color: #22C55E; }
.t-err { color: #EF4444; }
.t-warn { color: #EAB308; }
.t-info { color: #3B82F6; }
.t-sys { color: #A855F7; }
.t-time { color: #475569; font-size: 10px; }

.agent-card {
    background: #0D0E14; border: 1px solid #1E2030;
    border-radius: 12px; padding: 18px; margin-bottom: 12px;
    position: relative; transition: all 0.2s;
}
.agent-card:hover { border-color: #3B82F6; }
.agent-name { font-size: 15px; font-weight: 700; color: #E2E8F0; margin-bottom: 2px; }
.agent-role { font-size: 11px; color: #64748B; }
.agent-id { font-size: 10px; color: #334155; font-family: 'JetBrains Mono', monospace; margin-top: 6px; }

.section-header {
    font-size: 11px; font-weight: 700; color: #475569;
    text-transform: uppercase; letter-spacing: 2px;
    margin-bottom: 12px; padding-bottom: 8px; border-bottom: 1px solid #1E2030;
}

.queue-topic { font-size: 13px; font-weight: 600; color: #CBD5E1; }
.queue-meta { font-size: 10px; color: #475569; margin-top: 1px; }

.stButton button {
    background: #1E2030 !important; color: #94A3B8 !important;
    border: 1px solid #2D3748 !important; border-radius: 8px !important;
    font-size: 12px !important; font-weight: 600 !important;
}
.stButton button:hover {
    background: #2D3748 !important; color: #E2E8F0 !important; border-color: #3B82F6 !important;
}
button[kind="primary"] {
    background: linear-gradient(135deg, #3B82F6, #2563EB) !important;
    color: white !important; border: none !important;
}
button[kind="primary"]:hover { opacity: 0.9 !important; }

.stTextInput input, .stTextArea textarea {
    background: #0D0E14 !important; border: 1px solid #1E2030 !important;
    color: #E2E8F0 !important; border-radius: 8px !important;
}
.stMultiSelect [data-baseweb="tag"] { background: #1E2030 !important; }
div[data-testid="stSidebarContent"] { padding: 1rem; }
.stRadio label { color: #94A3B8 !important; font-size: 13px !important; }
.stDivider { border-color: #1E2030 !important; }
h1, h2, h3, h4 { color: #E2E8F0 !important; }
p, label { color: #94A3B8 !important; }
</style>
""", unsafe_allow_html=True)

# --- მონაცემების წამოღება ---
@st.cache_data(ttl=5)
def get_data():
    try:
        keys = supabase.table("api_vault").select("*").execute().data
        agents = supabase.table("agents").select("*").execute().data
        pipelines = supabase.table("content_pipeline").select("*").order("created_at", desc=True).limit(50).execute().data
        logs = supabase.table("task_logs").select("*").order("created_at", desc=True).limit(50).execute().data
        return keys, agents, pipelines, logs
    except Exception:
        return [], [], [], []

keys_data, agents_data, pipeline_data, logs_data = get_data()

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# დიალოგები
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
@st.dialog("📄 მისიის შედეგი")
def show_result(topic, content):
    st.markdown(f"**თემა:** `{topic}`")
    st.divider()
    if content:
        st.markdown(content)
    else:
        st.warning("შედეგი ჯერ არ არის.")
    if st.button("დახურვა", use_container_width=True):
        st.rerun()

@st.dialog("⚙️ აგენტის მართვა")
def edit_agent_dialog(agent):
    with st.expander("🔍 Raw Data", expanded=False):
        st.json(agent)
    st.divider()
    col_left, col_right = st.columns([1, 1.2])
    with col_left:
        st.markdown("**პარამეტრები**")
        with st.form(key=f"edit_{agent['agent_id']}"):
            new_name = st.text_input("სახელი", value=agent['display_name'])
            new_role = st.text_input("როლი", value=agent['role_title'])
            status_list = ["idle", "active", "sleeping"]
            curr_idx = status_list.index(agent['current_status']) if agent.get('current_status') in status_list else 0
            new_status = st.selectbox("სტატუსი", status_list, index=curr_idx)
            if st.form_submit_button("✅ შენახვა", use_container_width=True):
                supabase.table("agents").update({
                    "display_name": new_name, "role_title": new_role,
                    "current_status": new_status, "updated_at": datetime.now().isoformat()
                }).eq("agent_id", agent['agent_id']).execute()
                st.success("განახლდა!")
                time.sleep(1)
                st.rerun()
    with col_right:
        st.markdown("**System Prompt**")
        current_prompt = agent.get('system_prompt', '') or ''
        new_prompt = st.text_area("ინსტრუქცია", value=current_prompt, height=300, key=f"prompt_{agent['agent_id']}")
        if st.button("💾 პრომპტის შენახვა", use_container_width=True):
            supabase.table("agents").update({
                "system_prompt": new_prompt, "updated_at": datetime.now().isoformat()
            }).eq("agent_id", agent['agent_id']).execute()
            st.success("პრომპტი შენახულია!")
            time.sleep(1)
            st.rerun()

@st.dialog("🔑 API გასაღების რედაქტირება")
def edit_key_dialog(key_obj):
    with st.form("edit_key_form"):
        k_name = st.text_input("სახელი", value=key_obj['key_name'])
        k_prov = st.text_input("Provider", value=key_obj['provider'])
        k_val = st.text_input("API Key", value="****", type="password")
        k_status = st.selectbox("სტატუსი", ["ready", "error", "busy"],
                                index=0 if key_obj['status'] == 'ready' else 1)
        if st.form_submit_button("💾 შენახვა", use_container_width=True):
            upd = {"key_name": k_name, "provider": k_prov.lower(), "status": k_status}
            if k_val != "****":
                upd["api_key"] = k_val
            supabase.table("api_vault").update(upd).eq("id", key_obj['id']).execute()
            st.success("განახლდა!")
            time.sleep(1)
            st.rerun()

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SIDEBAR
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:10px 0 20px;">
        <div style="font-size:32px;">⚡</div>
        <div style="font-size:16px; font-weight:800; color:#E2E8F0; margin-top:4px;">AI CORP</div>
        <div style="font-size:10px; color:#475569; letter-spacing:2px;">MISSION CONTROL</div>
    </div>
    """, unsafe_allow_html=True)

    menu = st.radio("", [
        "🏠  Overview",
        "🚀  Launchpad",
        "🔑  API Vault",
        "🤖  Agents"
    ], label_visibility="collapsed")

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    worker = next((a for a in agents_data if a['agent_id'] == "GR-01"), None)
    worker_status = worker.get('current_status', 'idle') if worker else 'idle'
    active_mission = next((p for p in pipeline_data if p['status'] in ['initializing', 'working']), None)

    # ✅ content_ready პოსტების რაოდენობა
    content_ready_count = sum(1 for p in pipeline_data if p['status'] == 'content_ready')

    ws_color = "#22C55E" if worker_status == 'active' else "#EAB308" if worker_status == 'sleeping' else "#64748B"
    ws_icon = "🟢" if worker_status == 'active' else "🟡" if worker_status == 'sleeping' else "⚪"

    st.markdown(f"""
    <div class="dark-card" style="margin-bottom:8px;">
        <div class="stat-label">Worker სტატუსი</div>
        <div style="font-size:14px; font-weight:700; color:{ws_color}; margin-top:4px;">{ws_icon} {worker_status.upper()}</div>
        <div class="stat-sub">ID: GR-01</div>
    </div>
    """, unsafe_allow_html=True)

    ready_keys = sum(1 for k in keys_data if k['status'] == 'ready')
    total_keys = len(keys_data)
    completed = sum(1 for p in pipeline_data if p['status'] in ['completed', 'routed', 'content_ready'])

    st.markdown(f"""
    <div class="dark-card" style="margin-bottom:8px;">
        <div style="display:flex; justify-content:space-between; margin-bottom:6px;">
            <span class="stat-label">API გასაღებები</span>
            <span style="font-size:12px; color:#22C55E; font-weight:700;">{ready_keys}/{total_keys}</span>
        </div>
        <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
            <span class="stat-label">შესრულებული</span>
            <span style="font-size:12px; color:#3B82F6; font-weight:700;">{completed}</span>
        </div>
        <div style="display:flex; justify-content:space-between;">
            <span class="stat-label">Router-ის მოლოდინში</span>
            <span style="font-size:12px; color:#A855F7; font-weight:700;">{content_ready_count}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # ✅ Worker კონტროლი
    st.markdown('<div style="font-size:10px; color:#475569; text-transform:uppercase; letter-spacing:1px; margin-bottom:6px;">Worker</div>', unsafe_allow_html=True)
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("🚀 გაღვიძება", use_container_width=True, type="primary"):
            with st.spinner("..."):
                supabase.table("agents").update({"current_status": "idle"}).eq("agent_id", "GR-01").execute()
                time.sleep(1)
                res = trigger_github_worker()
                if res == 204:
                    st.toast("ვორკერი იღვიძებს!", icon="🚀")
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error(f"შეცდომა: {res}")
    with col_b:
        if st.button("💤 ძილი", use_container_width=True):
            supabase.table("agents").update({"current_status": "sleeping"}).eq("agent_id", "GR-01").execute()
            st.toast("დაიძინა", icon="😴")
            time.sleep(0.5)
            st.rerun()

    st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

    # ✅ Router კონტროლი
    st.markdown('<div style="font-size:10px; color:#475569; text-transform:uppercase; letter-spacing:1px; margin-bottom:6px;">Router</div>', unsafe_allow_html=True)
    router_label = f"🔀 Router ({content_ready_count})" if content_ready_count > 0 else "🔀 Router"
    if st.button(router_label, use_container_width=True):
        with st.spinner("..."):
            res = trigger_github_router()
            if res == 204:
                st.toast(f"Router გაეშვა! {content_ready_count} პოსტი დაანაწილებს.", icon="🔀")
                time.sleep(1)
                st.rerun()
            else:
                st.error(f"შეცდომა: {res}")

    st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

    if st.button("🛑 EMERGENCY RESET", use_container_width=True):
        supabase.table("content_pipeline").update({"status": "terminated"}).neq("status", "completed").execute()
        supabase.table("agents").update({"current_status": "idle"}).neq("agent_id", "").execute()
        st.toast("სისტემა გადაიტვირთა", icon="🛑")
        st.rerun()

    st.markdown(f'<div style="text-align:center; margin-top:20px;"><div style="font-size:10px; color:#1E2030;">v2.4 · {datetime.now().strftime("%H:%M")}</div></div>', unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 🏠 OVERVIEW
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
if "Overview" in menu:
    st.markdown("""
    <div style="margin-bottom:24px;">
        <h1 style="font-size:24px; font-weight:800; margin:0;">🛰️ Mission Control Center</h1>
        <p style="color:#475569; margin:4px 0 0; font-size:13px;">AI Corporation · Real-time Operations Dashboard</p>
    </div>
    """, unsafe_allow_html=True)

    m1, m2, m3, m4, m5 = st.columns(5)
    total_missions = len(pipeline_data)
    completed_m = sum(1 for p in pipeline_data if p['status'] == 'completed')
    failed_m = sum(1 for p in pipeline_data if p['status'] == 'failed')
    active_agents = sum(1 for a in agents_data if a.get('current_status') == 'active')
    success_rate = int((completed_m / total_missions * 100) if total_missions > 0 else 0)

    with m1: st.metric("სულ მისიები", total_missions)
    with m2: st.metric("შესრულებული", completed_m, delta=f"+{completed_m}")
    with m3: st.metric("წარუმატებელი", failed_m, delta=f"-{failed_m}" if failed_m else "0")
    with m4: st.metric("აქტიური აგენტები", f"{active_agents}/{len(agents_data)}")
    with m5: st.metric("წარმატების %", f"{success_rate}%")

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

    left_col, right_col = st.columns([1.4, 1])

    with left_col:
        if active_mission:
            st.markdown(f"""
            <div class="mission-banner working">
                <div class="pulse-dot working"></div>
                <div>
                    <div class="banner-title">⚙️ მიმდინარეობს: "{active_mission['topic']}"</div>
                    <div class="banner-sub">სტატუსი: {active_mission['status'].upper()} · Worker: GR-01</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        elif worker_status == 'sleeping':
            st.markdown("""
            <div class="mission-banner sleeping">
                <div class="pulse-dot sleeping"></div>
                <div>
                    <div class="banner-title">💤 ვორკერს სძინავს</div>
                    <div class="banner-sub">ახალი მისიის მოლოდინში</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="mission-banner idle">
                <div class="pulse-dot idle"></div>
                <div>
                    <div class="banner-title">✅ სისტემა მზადაა</div>
                    <div class="banner-sub">IDLE · ველოდებით ახალ დავალებას</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('<div class="section-header">ბოლო მისიები</div>', unsafe_allow_html=True)
        for task in pipeline_data[:8]:
            s = task.get('status', 'unknown')
            bar_color = "#3B82F6" if s == 'working' else "#22C55E" if s == 'completed' else "#A855F7" if s == 'content_ready' else "#EAB308" if s == 'routed' else "#EF4444" if s == 'failed' else "#475569"
            created = task.get('created_at', '')[:16].replace('T', ' ')
            c1, c2, c3 = st.columns([0.05, 0.7, 0.25])
            with c1:
                st.markdown(f'<div style="width:3px;height:38px;background:{bar_color};border-radius:2px;margin-top:4px;"></div>', unsafe_allow_html=True)
            with c2:
                platforms = task.get('platforms', [])
                platform_str = ' · '.join(platforms) if platforms else ''
                st.markdown(f'<div class="queue-topic">{task["topic"]}</div><div class="queue-meta">{created} · {s.upper()} {f"· {platform_str}" if platform_str else ""}</div>', unsafe_allow_html=True)
            with c3:
                if s == 'completed':
                    if st.button("👁️", key=f"ov_view_{task['id']}", use_container_width=True):
                        show_result(task['topic'], task.get('result'))
                else:
                    st.markdown(f'<span class="pill pill-{s}">{s}</span>', unsafe_allow_html=True)

    with right_col:
        st.markdown('<div class="section-header">⚡ Live Terminal</div>', unsafe_allow_html=True)
        log_html = ""
        if logs_data:
            for log in reversed(logs_data[-20:]):
                stage = log.get('stage', 'SYS')
                msg = log.get('message', '')
                status = log.get('status', 'info')
                created = log.get('created_at', '')
                time_str = created[11:19] if created else ''
                css = {'success': 't-ok', 'error': 't-err', 'warning': 't-warn', 'info': 't-info'}.get(status, 't-info')
                log_html += f'<span class="t-time">{time_str}</span> <span class="{css}">[{stage}]</span> {msg}\n'
        else:
            log_html = '<span class="t-warn">💤 ლოგები არ არის...</span>'
        st.markdown(f'<div class="terminal">{log_html}</div>', unsafe_allow_html=True)

        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        st.markdown('<div class="section-header">📊 მისიების სტატისტიკა</div>', unsafe_allow_html=True)
        if pipeline_data:
            df = pd.DataFrame(pipeline_data)
            status_counts = df['status'].value_counts().reset_index()
            status_counts.columns = ['Status', 'Count']
            color_map = {
                'completed': '#22C55E', 'working': '#3B82F6',
                'failed': '#EF4444', 'initializing': '#A855F7',
                'content_ready': '#A855F7', 'routed': '#EAB308',
                'terminated': '#475569'
            }
            fig = go.Figure(data=[go.Pie(
                labels=status_counts['Status'], values=status_counts['Count'],
                hole=0.65,
                marker_colors=[color_map.get(s, '#64748B') for s in status_counts['Status']],
                textinfo='none'
            )])
            fig.update_layout(
                paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                showlegend=True, legend=dict(font=dict(color='#64748B', size=11)),
                margin=dict(t=0, b=0, l=0, r=0), height=200
            )
            st.plotly_chart(fig, use_container_width=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 🚀 LAUNCHPAD
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
elif "Launchpad" in menu:
    st.markdown('<h2 style="margin-bottom:4px;">🚀 Mission Launchpad</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:#475569; font-size:13px; margin-bottom:20px;">ახალი მისიის გაშვება და პაიფლაინის მართვა</p>', unsafe_allow_html=True)

    left, right = st.columns([1, 1])

    with left:
        st.markdown('<div class="section-header">ახალი მისია</div>', unsafe_allow_html=True)
        with st.form("launch_form", clear_on_submit=True):
            topic = st.text_input("მისიის თემა *", placeholder="მაგ: AI ტრენდები საქართველოში 2026")
            brief = st.text_area("ბრიფი", placeholder="დეტალური ინსტრუქცია აგენტებისთვის...", height=100)
            col_p, col_pl = st.columns(2)
            with col_p:
                priority = st.select_slider("პრიორიტეტი", options=["Low", "Medium", "High", "Critical"], value="Medium")
            with col_pl:
                platforms = st.multiselect(
                    "პლატფორმები",
                    ["Telegram", "Instagram", "LinkedIn", "TikTok", "YouTube", "Twitter", "Pinterest"],
                    default=["Telegram"]
                )

            if st.form_submit_button("🚀 გაშვება + გაღვიძება", use_container_width=True, type="primary"):
                if topic:
                    supabase.table("content_pipeline").insert({
                        "topic": topic, "brief": brief,
                        "status": "initializing", "priority": priority,
                        "platforms": platforms,
                        "source": "manual",
                        "created_at": datetime.now().isoformat()
                    }).execute()

                    current_worker = supabase.table("agents")\
                        .select("current_status")\
                        .eq("agent_id", "GR-01")\
                        .maybe_single().execute()

                    worker_is_active = (
                        current_worker.data and
                        current_worker.data.get('current_status') == 'active'
                    )

                    if worker_is_active:
                        st.success("✅ მისია დაემატა რიგში! ვორკერი უკვე მუშაობს.")
                    else:
                        supabase.table("agents")\
                            .update({"current_status": "idle"})\
                            .eq("agent_id", "GR-01").execute()
                        time.sleep(1)
                        res = trigger_github_worker()
                        if res == 204:
                            st.success("✅ მისია გაეშვა და ვორკერი გაიღვიძა!")
                        else:
                            st.warning(f"⚠️ მისია დაემატა, მაგრამ გაღვიძება ვერ მოხდა: {res}")

                    time.sleep(1)
                    st.rerun()
                else:
                    st.warning("შეიყვანე მისიის თემა!")

    with right:
        st.markdown('<div class="section-header">პაიფლაინის რიგი</div>', unsafe_allow_html=True)
        for task in pipeline_data[:10]:
            s = task.get('status', 'unknown')
            bar_color = "#3B82F6" if s == 'working' else "#22C55E" if s == 'completed' else "#A855F7" if s == 'content_ready' else "#EAB308" if s == 'routed' else "#EF4444" if s == 'failed' else "#A855F7" if s == 'initializing' else "#475569"
            created = task.get('created_at', '')[:16].replace('T', ' ')
            platforms = task.get('platforms', [])
            platform_str = ' · '.join(platforms) if platforms else '—'

            c1, c2, c3 = st.columns([0.05, 0.65, 0.3])
            with c1:
                st.markdown(f'<div style="width:3px;height:40px;background:{bar_color};border-radius:2px;margin-top:6px;"></div>', unsafe_allow_html=True)
            with c2:
                st.markdown(f'<div class="queue-topic">{task["topic"]}</div><div class="queue-meta">{created} · {platform_str}</div>', unsafe_allow_html=True)
            with c3:
                if s == 'completed':
                    if st.button("👁️ ნახვა", key=f"lp_view_{task['id']}", use_container_width=True):
                        show_result(task['topic'], task.get('result'))
                elif s == 'content_ready':
                    st.markdown(f'<span class="pill pill-content_ready">Router-ის მოლოდინში</span>', unsafe_allow_html=True)
                elif s == 'routed':
                    st.markdown(f'<span class="pill pill-routed">დანაწილდა</span>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<span class="pill pill-{s}">{s.upper()}</span>', unsafe_allow_html=True)

        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        st.markdown('<div class="section-header">⚡ Live Logs</div>', unsafe_allow_html=True)
        log_html = ""
        for log in reversed(logs_data[-12:]):
            stage = log.get('stage', 'SYS')
            msg = log.get('message', '')
            status = log.get('status', 'info')
            t = log.get('created_at', '')[11:19]
            css = {'success': 't-ok', 'error': 't-err', 'warning': 't-warn', 'info': 't-info'}.get(status, 't-info')
            log_html += f'<span class="t-time">{t}</span> <span class="{css}">[{stage}]</span> {msg}\n'
        st.markdown(f'<div class="terminal" style="min-height:150px; max-height:200px;">{log_html or "<span class=t-warn>💤 ლოგები ცარიელია</span>"}</div>', unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 🔑 API VAULT
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
elif "Vault" in menu:
    st.markdown('<h2 style="margin-bottom:4px;">🔑 API Vault</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:#475569; font-size:13px; margin-bottom:20px;">API გასაღებების მართვა და მონიტორინგი</p>', unsafe_allow_html=True)

    ready_k = sum(1 for k in keys_data if k['status'] == 'ready')
    error_k = sum(1 for k in keys_data if k['status'] == 'error')
    busy_k = sum(1 for k in keys_data if k['status'] == 'busy')
    providers = len(set(k['provider'] for k in keys_data))

    c1, c2, c3, c4, c5 = st.columns(5)
    with c1: st.markdown(f'<div class="stat-card"><div class="stat-label">სულ</div><div class="stat-value">{len(keys_data)}</div></div>', unsafe_allow_html=True)
    with c2: st.markdown(f'<div class="stat-card"><div class="stat-label">Ready</div><div class="stat-value" style="color:#22C55E">{ready_k}</div></div>', unsafe_allow_html=True)
    with c3: st.markdown(f'<div class="stat-card"><div class="stat-label">Busy</div><div class="stat-value" style="color:#3B82F6">{busy_k}</div></div>', unsafe_allow_html=True)
    with c4: st.markdown(f'<div class="stat-card"><div class="stat-label">Error</div><div class="stat-value" style="color:#EF4444">{error_k}</div></div>', unsafe_allow_html=True)
    with c5: st.markdown(f'<div class="stat-card"><div class="stat-label">Providers</div><div class="stat-value">{providers}</div></div>', unsafe_allow_html=True)

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">გასაღებების რეესტრი</div>', unsafe_allow_html=True)

    h1, h2, h3, h4, h5, h6, h7 = st.columns([1, 1.5, 1, 0.8, 1, 0.7, 0.7])
    for h, t in zip([h1,h2,h3,h4,h5,h6,h7], ["PROVIDER","KEY NAME","STATUS","USAGE","LAST USED","EDIT","RESET"]):
        h.markdown(f'<div style="font-size:10px;color:#475569;font-weight:700;letter-spacing:1px;">{t}</div>', unsafe_allow_html=True)

    for k in keys_data:
        col1, col2, col3, col4, col5, col6, col7 = st.columns([1, 1.5, 1, 0.8, 1, 0.7, 0.7])
        col1.markdown(f'<span style="color:#E2E8F0;font-weight:700;font-size:13px;">{k["provider"].upper()}</span>', unsafe_allow_html=True)
        col2.markdown(f'<span style="color:#94A3B8;font-size:12px;">{k["key_name"]}</span>', unsafe_allow_html=True)
        col3.markdown(f'<span class="pill pill-{k["status"]}">{k["status"].upper()}</span>', unsafe_allow_html=True)
        col4.markdown(f'<span style="color:#64748B;font-size:12px;">{k.get("usage_count", 0)}x</span>', unsafe_allow_html=True)
        last_used = k.get('last_used', '')[:10] if k.get('last_used') else 'N/A'
        col5.markdown(f'<span style="color:#64748B;font-size:11px;">{last_used}</span>', unsafe_allow_html=True)
        if col6.button("✏️", key=f"edit_k_{k['id']}", use_container_width=True):
            edit_key_dialog(k)
        if col7.button("🔄", key=f"reset_k_{k['id']}", use_container_width=True):
            supabase.table("api_vault").update({"status": "ready", "error_message": None}).eq("id", k['id']).execute()
            st.toast(f"{k['provider']} გადაიტვირთა!", icon="🔄")
            st.rerun()

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 🤖 AGENTS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
elif "Agents" in menu:
    st.markdown('<h2 style="margin-bottom:4px;">🤖 Agent Laboratory</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:#475569; font-size:13px; margin-bottom:20px;">აგენტების კონფიგურაცია და მონიტორინგი</p>', unsafe_allow_html=True)

    if agents_data:
        cols = st.columns(3)
        for i, agent in enumerate(agents_data):
            status = agent.get('current_status', 'idle')
            status_color = "#22C55E" if status == 'active' else "#EAB308" if status == 'sleeping' else "#64748B"
            last_active = agent.get('last_active', '')[:16].replace('T', ' ') if agent.get('last_active') else 'N/A'
            perf = agent.get('performance_score', 100)

            with cols[i % 3]:
                st.markdown(f"""
                <div class="agent-card">
                    <span class="pill pill-{status}" style="position:absolute;top:14px;right:14px;">{status.upper()}</span>
                    <div style="font-size:28px; margin-bottom:10px;">{agent.get('custom_emoji', '🤖')}</div>
                    <div class="agent-name">{agent['display_name']}</div>
                    <div class="agent-role">{agent['role_title']}</div>
                    <div class="agent-id">ID: {agent['agent_id']}</div>
                    <div style="margin-top:12px; padding-top:10px; border-top:1px solid #1E2030; display:flex; justify-content:space-between;">
                        <span style="font-size:10px; color:#475569;">Performance</span>
                        <span style="font-size:11px; font-weight:700; color:{status_color};">{perf}%</span>
                    </div>
                    <div style="font-size:10px; color:#334155; margin-top:4px;">ბოლო აქტიური: {last_active}</div>
                </div>
                """, unsafe_allow_html=True)

                if st.button("⚙️ მართვა", key=f"agent_btn_{agent['agent_id']}", use_container_width=True):
                    edit_agent_dialog(agent)
    else:
        st.warning("აგენტები ვერ მოიძებნა.")
