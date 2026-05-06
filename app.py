import streamlit as st
import sqlite3
import hashlib

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="MathRole Erl", page_icon="🔢", layout="centered")

# Custom CSS Aesthetic
st.markdown("""
    <style>
    .stButton>button { width: 100%; border-radius: 10px; height: 3em; background-color: #007bff; color: white; }
    .result-box { padding: 20px; border-radius: 15px; background-color: #ffffff; box-shadow: 0 4px 6px rgba(0,0,0,0.1); text-align: center; }
    .base-number { font-size: 50px; font-weight: bold; color: #333; }
    </style>
    """, unsafe_allow_html=True)

# --- FUNGSI KEAMANAN ---
def make_hash(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

def login_user(username, password):
    conn = sqlite3.connect('users.db') # Baca file database yang dibuat setup_db.py
    c = conn.cursor()
    # Mencocokkan username dan hash password
    c.execute('SELECT * FROM userstable WHERE username =? AND password =?', (username, make_hash(password)))
    data = c.fetchone()
    conn.close()
    return data

# --- LOGIKA SESSION ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_data = None

if not st.session_state.logged_in:
    st.title("🔐 Secure Login")
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type='password')
        submit = st.form_submit_button("Masuk")
        
        if submit:
            result = login_user(username, password)
            if result:
                st.session_state.logged_in = True
                st.session_state.user_data = result
                st.rerun()
            else:
                st.error("Login Gagal! Username/Password tidak ditemukan di database.")
else:
    # Ambil data dari hasil query database tadi
    _, _, user_role, base_val = st.session_state.user_data
    
    st.sidebar.write(f"User: **{user_role}**")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    st.title("🏠 Dashboard")
    
    st.markdown(f"""
        <div class="result-box">
            <p>Base Angka Role Anda:</p>
            <div class="base-number">{base_val}</div>
        </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Fitur Kalkulasi
    st.subheader("🧮 Operasi Angka")
    col1, col2 = st.columns([2, 1])
    with col1:
        input_num = st.number_input("Masukkan angka (0-9):", 0, 9, 0)
    with col2:
        ops = st.radio("Pilih:", ["Tambah", "Kurang"])

    hasil = (base_val + input_num) if ops == "Tambah" else (base_val - input_num)
    simbol = "+" if ops == "Tambah" else "-"

    st.markdown(f"""
        <div class="result-box" style="border-top: 5px solid #007bff; margin-top:20px;">
            <p style="font-size: 20px;">Hasil: {base_val} {simbol} {input_num} =</p>
            <h2 style="color: #007bff;">{hasil}</h2>
        </div>
    """, unsafe_allow_html=True)