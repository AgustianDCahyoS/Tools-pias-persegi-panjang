import streamlit as st
import numpy as np
st.markdown("""
<style>
body{
backgorund-color : #0f172a; 
}
.block-container {
max-width: 600px;
margin: auto;
}
h1 {
text-align: center;
color: white ;
}
label,p{
color: white !important;
}
.result-box {
background-color :white;
padding: 20 px;
border-radius: 10 px;
margin-top 20 px;
color: black;
}

</style>""",unsafe_allow_html=True)

st.markdown("<h1>Tools Menghitung Cepat Pias Persegi Panjang</h1>",unsafe_allow_html=True)
st.markdown("---")

fungsi= st.text_input("Fungsi f(x)",value="x**2")

a, b= st.columns(2)
with a:
    batas_bawah= st.number_input ("Batas Bawah (a)",value =0.0)
with b:
    batas_atas = st.number_input("Bata atas (b)", value=1.0)
jumlah_pias = st.number_input("Jumlah pias (n)", min_value=4)  

metode=st.radio(
    "Metode pias",["Kiri","Kanan","Titik Tengah"]
)

def f(x):
    return eval (fungsi,{"x":x, "np":np})

if st.button("Hitung Integral"):
    dx = (batas_atas - batas_bawah) /jumlah_pias
    x=np.linspace(batas_bawah, batas_atas, jumlah_pias +1)


if metode =="Kiri":
    hasil =np.sum(f(x[:-1])*dx)
elif metode== "Kanan":
    hasil =np.sum(f(x[:1])*dx)
else: 
    Titik_Tengah= (x[:-1] + x[1:]) /2
    hasil = np.sum(f(Titik_Tengah) * dx)

st.markdown(f"""
<div class= "result-box">
<h3>Hasil Perhitungan</h3>)
<p><b>Metode:<b> {metode}<p>
<p><b>Nilai integral (aproksimasi):</b> {hasil}</p>
</div>""",unsafe_allow_html=True
)
