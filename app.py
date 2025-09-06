import streamlit as st
import pandas as pd

# --- Page Config ---
st.set_page_config(page_title="Per-Unit System Calculator", page_icon="⚡", layout="centered")

# --- Custom CSS ---
st.markdown("""
    <style>
    body {
        background-color: #f8f9fa;
    }
    .main-title {
        text-align: center;
        font-size: 2.2em;
        color: #2c3e50;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .sub-title {
        text-align: center;
        font-size: 1.1em;
        color: #7f8c8d;
        margin-bottom: 30px;
    }
    .stButton>button {
        background-color: #2ecc71;
        color: white;
        font-weight: bold;
        border-radius: 8px;
        padding: 0.6em 1.2em;
        border: none;
    }
    .stButton>button:hover {
        background-color: #27ae60;
        color: white;
    }
    .result-table {
        border-radius: 10px;
        overflow: hidden;
    }
    footer {
        text-align: center;
        color: #95a5a6;
        font-size: 0.8em;
        margin-top: 50px;
    }
    </style>
""", unsafe_allow_html=True)

# --- Title ---
st.markdown('<div class="main-title">⚡ Per-Unit System Calculator</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Easily compute base quantities and per-unit values for power systems</div>', unsafe_allow_html=True)

# --- Sidebar for Input ---
st.sidebar.header("🔧 Input Parameters")
S_base = st.sidebar.number_input("Base Power S_base (MVA)", min_value=0.1, value=100.0, step=10.0)
V_base = st.sidebar.number_input("Base Voltage V_base (kV)", min_value=0.1, value=220.0, step=1.0)

st.sidebar.subheader("Actual Values (optional)")
S = st.sidebar.number_input("Actual Power S (MVA)", min_value=0.0, value=0.0, step=1.0)
V = st.sidebar.number_input("Actual Voltage V (kV)", min_value=0.0, value=0.0, step=1.0)
I = st.sidebar.number_input("Actual Current I (A)", min_value=0.0, value=0.0, step=1.0)
Z = st.sidebar.number_input("Actual Impedance Z (Ω)", min_value=0.0, value=0.0, step=1.0)

# --- Main Calculation ---
if st.sidebar.button("🔍 Calculate"):
    try:
        # Base values
        I_base = S_base * 1e6 / (3 ** 0.5 * V_base * 1e3)
        Z_base = (V_base * 1e3) ** 2 / (S_base * 1e6)

        results = {
            "Base Current (A)": round(I_base, 4),
            "Base Impedance (Ω)": round(Z_base, 4),
        }

        # Per-unit values
        if S > 0:
            results["S (p.u.)"] = round(S / S_base, 4)
        if V > 0:
            results["V (p.u.)"] = round(V / V_base, 4)
        if I > 0:
            results["I (p.u.)"] = round(I / I_base, 4)
        if Z > 0:
            results["Z (p.u.)"] = round(Z / Z_base, 4)

        df = pd.DataFrame(list(results.items()), columns=["Quantity", "Value"])

        st.success("✅ Calculation Complete")
        st.markdown("### 📊 Results")
        st.dataframe(df, use_container_width=True)

    except Exception as e:
        st.error(f"❌ Error: {e}")

# --- Footer ---
st.markdown("<footer>Developed with ⚡ by an Electrical Engineer | Streamlit UI</footer>", unsafe_allow_html=True)
