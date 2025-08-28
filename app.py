import requests
import streamlit as st

API_URL = "https://zohocrm1-production.up.railway.app/colleges/name"

st.set_page_config(page_title="College Dropdown", layout="centered")
st.markdown("""
<style>
html, body { font-family: Arial, sans-serif; }
.block-container { padding-top: 1rem; max-width: 580px; }
label, .stSelectbox label { font-weight: 600; }
</style>
""", unsafe_allow_html=True)

st.title("College Dropdown")

@st.cache_data(ttl=300)
def get_college_names():
    r = requests.get(API_URL, timeout=12)
    r.raise_for_status()
    data = r.json()
    return [c["name"] for c in data.get("colleges", []) if isinstance(c, dict) and "name" in c]

col1, col2 = st.columns([1,1])
with col1:
    if st.button("Refresh"):
        get_college_names.clear()
        st.rerun()

error = None
names = []
try:
    names = get_college_names()
except Exception as e:
    error = str(e)

if error:
    st.error("Failed to load colleges")
    st.stop()

options = ["Select College"] + sorted(set(names))
choice = st.selectbox("Select College", options, index=0)
if choice != "Select College":
    st.success(f"Selected college: {choice}")
