import streamlit as st
import numpy as np

st.markdown("""
<style>
.stApp {
    background-color: #0f172a; 
}
.block-container {
    max-width: 600px;
    padding-top: 1rem !important;
    padding-bottom: 0rem !important;
    margin: auto;
div.stVerticalBlock {
    gap: 0.5rem !important;
}    
}
h1 {
    text-align: center;
    color: white;
}
label, p, span {
    color: white !important;
}
.result-box {
    background-color: white;
    padding: 20px;
    border-radius: 10px;
    margin-top: 20px;
    color: black !important;
}
.result-box p, .result-box h3, .result-box b {
    color: black !important;
}
</style>""", unsafe_allow_html=True)

st.markdown("<h1>Tools Menghitung Cepat Pias Persegi Panjang</h1>", unsafe_allow_html=True)
st.markdown("---")

fungsi_input = st.text_input("Fungsi f(x)", value="x**2")

col1, col2 = st.columns(2)
with col1:
    batas_bawah = st.number_input("Batas Bawah (a)", value=0.0)
with col2:
    batas_atas = st.number_input("Batas Atas (b)", value=1.0)

jumlah_pias = st.number_input("Jumlah pias (n)", min_value=1, value=10)

metode = st.radio(
    "Metode pias", ["Kiri", "Kanan", "Titik Tengah"]
)

def f(x):
    return eval(fungsi_input, {"x": x, "np": np})

if st.button("Hitung Integral"):
    try:
        dx = (batas_atas - batas_bawah) / jumlah_pias
        x = np.linspace(batas_bawah, batas_atas, jumlah_pias + 1)
        
        if metode == "Kiri":
            hasil = np.sum(f(x[:-1]) * dx)
        elif metode == "Kanan":
            hasil = np.sum(f(x[1:]) * dx)
        else:
            titik_tengah = (x[:-1] + x[1:]) / 2
            hasil = np.sum(f(titik_tengah) * dx)
            
        st.markdown(f"""
<div class="result-box">
<h3>Hasil Perhitungan</h3>
<p><b>Metode:</b> {metode}</p>
<p><b>Nilai integral (aproksimasi):</b> {hasil:.4f}</p>
</div>""", unsafe_allow_html=True)

    except Exception as e:
        st.error(f"Terjadi kesalahan pada penulisan fungsi: {e}")