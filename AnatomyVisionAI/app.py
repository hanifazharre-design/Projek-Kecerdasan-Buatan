import streamlit as st
from PIL import Image
import time
import importlib
import utils.organ_info
importlib.reload(utils.organ_info)
import pandas as pd
from utils.predict import load_model, predict_organ
from utils.organ_info import ORGAN_INFO
import utils.dashboard_ui
importlib.reload(utils.dashboard_ui)
from utils.dashboard_ui import render_dashboard
from utils.css_loader import load_css
import utils.sidebar_ui
importlib.reload(utils.sidebar_ui)
from utils.sidebar_ui import render_custom_sidebar

# ==========================================
# KONFIGURASI HALAMAN UTAMA STREAMLIT
# ==========================================
st.set_page_config(
    page_title="AnatomyVision AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# KUSTOMISASI CSS (Tampilan Modern)
# ==========================================
# Load centralized CSS from styles/style.css
load_css()

# ==========================================
# INISIALISASI SESSION STATE
# ==========================================
# Session state digunakan untuk mempertahankan data (seperti riwayat deteksi)
# saat aplikasi di-refresh (rerun) akibat interaksi user.
if 'history' not in st.session_state:
    st.session_state.history = []
if 'current_image' not in st.session_state:
    st.session_state.current_image = None
if 'current_result' not in st.session_state:
    st.session_state.current_result = None

# ==========================================
# PEMUATAN MODEL (CACHED)
# ==========================================
# Menggunakan @st.cache_resource agar model tidak di-load ulang setiap kali ada interaksi UI.
@st.cache_resource
def get_model():
    return load_model()

model = get_model()

# ==========================================
# SIDEBAR (NAVIGASI)
# ==========================================
with st.sidebar:
    
    # Ambil halaman saat ini dari Query Parameters
    try:
        page = st.query_params.get("nav", "Dasbor")
    except AttributeError:
        # Fallback untuk versi Streamlit lama
        page = st.experimental_get_query_params().get("nav", ["Dasbor"])[0]

    # Cek apakah ada navigasi transit dari session state (contoh dari kuis anatomi)
    if "target_page" in st.session_state and st.session_state.target_page:
        page = st.session_state.target_page
        st.session_state.target_page = None # Reset
        st.query_params["nav"] = page

    # Render Sidebar Custom HTML
    render_custom_sidebar(current_page=page)

# ==========================================
# ROUTING HALAMAN
# ==========================================

if page == "Dasbor":
    render_dashboard()

elif page == "Kuis Anatomi":
    st.switch_page("pages/Kuis_Anatomi.py")


elif page == "Deteksi Organ":
    # --- HALAMAN DETEKSI ORGAN ---
    html_header = """
        <div style="text-align: center; margin-top: -10px; margin-bottom: 40px; padding: 40px; background: rgba(255, 255, 255, 0.6); backdrop-filter: blur(16px); border-radius: 24px; border: 1px solid rgba(255, 255, 255, 0.8); box-shadow: 0 10px 40px -10px rgba(0,0,0,0.06);">
            <div style="font-size: 3rem; margin-bottom: 16px;">🔬</div>
            <h1 style="color: #0f172a; font-weight: 800; font-size: 2.8rem; margin-bottom: 16px; letter-spacing: -0.03em;">
                Deteksi <span style="background: -webkit-linear-gradient(135deg, #4f46e5, #0ea5e9); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Organ AI</span>
            </h1>
            <p style="color: #64748b; font-size: 1.15rem; max-width: 600px; margin: 0 auto; line-height: 1.6;">Unggah gambar organ tubuh manusia untuk klasifikasi instan dan analisis mendalam menggunakan model Deep Learning.</p>
        </div>
    """
    st.markdown("".join([line.strip() for line in html_header.split("\n")]), unsafe_allow_html=True)
    
    # Tampilkan peringatan jika file model tidak ada di direktori
    if model is None:
        st.warning("⚠️ Model AI (`model/organ_classifier.keras`) tidak ditemukan! Aplikasi saat ini berjalan dalam **Mode Simulasi**.")
        
    # Widget Upload File
    uploaded_file = st.file_uploader("📂 Pilih gambar organ...", type=["jpg", "jpeg", "png"])
    
    # Tombol Reset
    if st.button("🔄 Reset Analisis", type="secondary"):
        st.session_state.current_image = None
        st.session_state.current_result = None
        st.rerun() # Memuat ulang halaman agar data dikosongkan
            
    if uploaded_file is not None:
        # Simpan state upload di session
        st.session_state.current_image = uploaded_file
        
        # Membuat layout 2 kolom (kiri: input, kanan: hasil)
        col_img, col_result = st.columns([1, 1.2], gap="large")
        
        with col_img:
            st.subheader("Preview Gambar")
            # Tampilkan gambar yang diunggah
            image = Image.open(uploaded_file)
            st.image(image, caption="Gambar Input", use_container_width=True)
            
            # Tombol untuk memicu analisis AI
            if st.button("🔍 Mulai Deteksi AI", use_container_width=True, type="primary"):
                
                # Animasi Loading
                with st.spinner("🤖 Menginisialisasi model Machine Learning..."):
                    time.sleep(0.5)
                
                # Widget Progress bar
                progress_text = "Mengekstraksi fitur gambar..."
                my_bar = st.progress(0, text=progress_text)
                
                for percent_complete in range(100):
                    time.sleep(0.015) # Delay simulasi loading
                    my_bar.progress(percent_complete + 1, text=f"Sedang mengklasifikasi: {percent_complete+1}%")
                
                # Panggil fungsi inferensi AI
                organ_name, conf = predict_organ(uploaded_file, model)
                
                # Simpan hasil deteksi ke session state
                st.session_state.current_result = {
                    "organ": organ_name,
                    "confidence": conf
                }
                
                # Simpan ke riwayat deteksi
                st.session_state.history.append({
                    "organ": organ_name,
                    "confidence": conf,
                    "waktu": time.strftime("%Y-%m-%d %H:%M:%S")
                })
                
                # Bersihkan progress bar setelah selesai
                my_bar.empty() 
        
        # Menampilkan Hasil Deteksi
        with col_result:
            st.subheader("📊 Hasil Analisis AI")
            
            # Mengecek apakah sudah ada hasil di session_state
            if st.session_state.current_result is not None:
                res = st.session_state.current_result
                organ = res["organ"]
                conf = res["confidence"]
                
                st.markdown(f"### Objek Terdeteksi: **{organ}**")
                st.progress(conf / 100, text=f"Tingkat Kepercayaan Model: {conf:.2f}%")
                st.write("")
                
                # Tarik informasi detail dari dictionary organ_info.py
                if organ in ORGAN_INFO:
                    info = ORGAN_INFO[organ]
                    
                    st.info(f"**Sistem Organ:** {info['sistem']}", icon="🧬")

                    tab1, tab2, tab3, tab4 = st.tabs(["📝 Info Dasar", "🍏 Nutrisi", "🏃 Gaya Hidup", "⚠️ Risiko & Tips"])
                    
                    with tab1:
                        st.subheader("🩺 Fungsi Biologis")
                        st.write(info['fungsi'])
                        st.divider()
                        st.subheader("💡 Fakta Medis")
                        st.write(f"*{info['fakta']}*")
                        st.divider()
                        st.subheader("📚 Referensi Edukasi")
                        st.caption(info.get('referensi', '-'))
                    
                    with tab2:
                        makanan_list = "\n".join([f"- {item}" for item in info.get('makanan', [])])
                        minuman_list = "\n".join([f"- {item}" for item in info.get('minuman', [])])
                        vitamin_list = "\n".join([f"- {item}" for item in info.get('vitamin', [])])
                        
                        st.success(f"**🥑 Rekomendasi Makanan**\n{makanan_list}")
                        st.success(f"**🍹 Rekomendasi Minuman**\n{minuman_list}")
                        st.success(f"**💊 Vitamin & Mineral**\n{vitamin_list}")
                        st.info(f"**💧 Target Asupan Air:** {info.get('air', '-')}")

                    with tab3:
                        kebiasaan_list = "\n".join([f"- {item}" for item in info.get('kebiasaan_sehat', [])])
                        hindari_list = "\n".join([f"- {item}" for item in info.get('hindari', [])])
                        
                        st.info(f"**✅ Kebiasaan Sehat**\n{kebiasaan_list}")
                        st.error(f"**❌ Harus Dihindari**\n{hindari_list}")
                        st.warning(f"**🏃 Olahraga Pendukung:** {info.get('olahraga', '-')}")

                    with tab4:
                        risiko_list = "\n".join([f"- {item}" for item in info.get('risiko', [])])
                        tips_list = "\n".join([f"- {item}" for item in info.get('tips', [])])
                        
                        st.error(f"**⚠️ Risiko Penyakit Utama**\n{risiko_list}")
                        st.success(f"**🛡️ Tips Menjaga Kesehatan**\n{tips_list}")
                else:
                    st.warning("Informasi edukasi untuk organ ini belum tersedia di database.")
            else:
                # Pesan default jika tombol deteksi belum diklik
                st.info("👈 Silakan klik tombol **'Mulai Deteksi AI'** pada panel sebelah kiri untuk melihat hasil analisis.")

elif page == "📈 Riwayat Deteksi":
    # --- HALAMAN RIWAYAT DETEKSI ---
    st.title("📜 Riwayat Deteksi")
    st.write("Daftar organ yang telah berhasil dianalisis oleh AI sebelumnya pada sesi ini.")
    
    if len(st.session_state.history) == 0:
        st.info("Belum ada riwayat deteksi. Silakan lakukan klasifikasi gambar pada menu 'Deteksi Organ'.")
    else:
        # Layout kolom untuk tombol aksi
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("🗑️ Hapus Semua Riwayat", type="secondary"):
                st.session_state.history = []
                st.rerun()
            import pandas as pd
            df_riwayat = pd.DataFrame(st.session_state.history)
            csv = df_riwayat.to_csv(index=False).encode('utf-8')
            
            st.download_button(
                label="📥 Unduh Riwayat (CSV)",
                data=csv,
                file_name='riwayat_deteksi_organ.csv',
                mime='text/csv',
                use_container_width=True
            )
            
        st.write("---")
        
        # Tampilkan riwayat dalam format kartu
        for idx, item in enumerate(reversed(st.session_state.history)):
            organ_name = item['organ']
            conf = item['confidence']
            waktu = item['waktu']
            
            html_history = f"""
            <div style="background: rgba(255, 255, 255, 0.8); backdrop-filter: blur(10px); padding: 24px; border-radius: 20px; border: 1px solid rgba(255,255,255,1); margin-bottom: 16px; box-shadow: 0 8px 24px -4px rgba(0,0,0,0.04); transition: transform 0.3s ease;" onmouseover="this.style.transform='translateY(-4px)'" onmouseout="this.style.transform='translateY(0)'">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div style="display: flex; gap: 16px; align-items: center;">
                        <div style="width: 48px; height: 48px; background: linear-gradient(135deg, #e0e7ff 0%, #ede9fe 100%); border-radius: 14px; display: flex; justify-content: center; align-items: center; font-size: 1.5rem; box-shadow: 0 4px 10px rgba(79, 70, 229, 0.15);">
                            🩺
                        </div>
                        <div>
                            <h3 style="color: #0f172a; margin: 0; font-size: 1.25rem; font-weight: 800;">#{len(st.session_state.history) - idx} - {organ_name}</h3>
                            <p style="color: #64748b; margin: 4px 0 0 0; font-size: 0.9rem; font-weight: 500;">🕒 {waktu}</p>
                        </div>
                    </div>
                    <span style="background: linear-gradient(135deg, #10b981 0%, #059669 100%); color: #ffffff; padding: 8px 20px; border-radius: 50px; font-weight: 800; font-size: 1rem; box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);">
                        {conf:.2f}%
                    </span>
                </div>
            </div>
            """
            st.markdown("".join([line.strip() for line in html_history.split("\n")]), unsafe_allow_html=True)

else:
    # Halaman Placeholder untuk menu baru
    html_placeholder = f"""
    <div style="text-align: center; padding: 100px 20px; background: rgba(255, 255, 255, 0.6); backdrop-filter: blur(16px); border-radius: 32px; border: 1px solid rgba(255,255,255,1); margin-top: 60px; box-shadow: 0 20px 40px -10px rgba(0,0,0,0.05);">
        <div style="font-size: 4rem; margin-bottom: 24px;">🚧</div>
        <h1 style="color: #0f172a; font-size: 3.5rem; font-weight: 800; margin-bottom: 20px; letter-spacing: -0.03em;">Under Construction</h1>
        <p style="color: #475569; font-size: 1.3rem; margin-bottom: 12px; line-height: 1.6;">Halaman <b>{page}</b> saat ini sedang dalam tahap pengembangan oleh tim medis & AI.</p>
        <p style="color: #94a3b8; font-size: 1.1rem;">Silakan kembali ke <b>Dasbor</b> atau <b>Deteksi Organ</b> menggunakan navigasi di sebelah kiri.</p>
    </div>
    """
    st.markdown("".join([line.strip() for line in html_placeholder.split("\n")]), unsafe_allow_html=True)
