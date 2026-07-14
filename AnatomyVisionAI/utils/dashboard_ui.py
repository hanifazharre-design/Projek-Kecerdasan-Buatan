import streamlit as st
import time

def render_dashboard():
    # ==========================================
    # SECTION 1: HERO DASHBOARD
    # ==========================================
    col_hero1, col_hero2 = st.columns([1.3, 1], gap="large")
    with col_hero1:
        st.markdown("""
            <div class="animate-fade-in" style="padding-top: 50px;">
                <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 24px;">
                    <img src="https://cdn-icons-png.flaticon.com/512/3003/3003254.png" width="48" style="filter: drop-shadow(0 8px 12px rgba(79, 70, 229, 0.3));" />
                    <span style="color: #4f46e5; font-weight: 800; font-size: 1.3rem; letter-spacing: 2px; text-transform: uppercase;">AnatomyVision AI</span>
                </div>
                <h1 style="color: #0f172a; font-size: 4rem; font-weight: 800; line-height: 1.15; margin-bottom: 24px; letter-spacing: -0.03em;">
                    Eksplorasi Medis Berbasis <span style="background: -webkit-linear-gradient(135deg, #4f46e5, #0ea5e9); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Kecerdasan Buatan</span>
                </h1>
                <p style="color: #64748b; font-size: 1.25rem; line-height: 1.7; margin-bottom: 48px; max-width: 95%;">
                    Platform Artificial Intelligence premium untuk pembelajaran anatomi tubuh manusia. Tingkatkan pemahaman medis Anda dengan presisi Deep Learning.
                </p>
            </div>
        """, unsafe_allow_html=True)

            
    with col_hero2:
        st.markdown("""
            <div class="animate-fade-in" style="padding: 20px; position: relative;">
                <div style="position: absolute; inset: 0; background: radial-gradient(circle at center, rgba(79,70,229,0.1) 0%, transparent 70%); z-index: -1;"></div>
                <img src="https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&q=80&w=1000" 
                     style="width: 100%; border-radius: 32px; box-shadow: 0 30px 60px rgba(37,99,235,0.25); transform: perspective(1000px) rotateY(-8deg) scale(1.02); transition: transform 0.5s ease;" 
                     onmouseover="this.style.transform='perspective(1000px) rotateY(0deg) scale(1.05)';"
                     onmouseout="this.style.transform='perspective(1000px) rotateY(-8deg) scale(1.02)';" />
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr style='margin: 80px 0; border: none; height: 1px; background: linear-gradient(90deg, transparent, #cbd5e1, transparent);' />", unsafe_allow_html=True)



    # ==========================================
    # SECTION 3: FITUR UNGGULAN
    # ==========================================
    st.markdown("<br/><br/><br/><h2 class='dash-title text-center'>✨ Fitur Unggulan</h2>", unsafe_allow_html=True)
    f1, f2, f3 = st.columns(3, gap="large")
    
    features = [
        ("🔍", "Deteksi Organ", "Identifikasi instan organ vital tubuh manusia dengan presisi tinggi."),
        ("🍎", "Panduan Nutrisi", "Rekomendasi makanan, vitamin, dan gaya hidup spesifik tiap organ."),
        ("🧠", "Kuis Anatomi", "Gamifikasi pembelajaran interaktif dengan desain kelas dunia.")
    ]
    
    for i, (icon, title, desc) in enumerate(features):
        col = [f1, f2, f3][i % 3]
        with col:
            st.markdown(f"""
                <div class="feat-card">
                    <div class="feat-card-icon">{icon}</div>
                    <h4 style="margin: 0 0 12px 0; color: #0f172a; font-size: 1.25rem; font-weight: 800;">{title}</h4>
                    <p style="margin: 0; color: #64748b; font-size: 1rem; line-height: 1.6;">{desc}</p>
                </div>
            """, unsafe_allow_html=True)

    # ==========================================
    # SECTION 4: CARA KERJA AI
    # ==========================================
    st.markdown("<br/><br/><br/><h2 class='dash-title text-center'>⚙️ Alur Pemrosesan AI</h2>", unsafe_allow_html=True)
    st.markdown("""
        <div class="timeline-container">
            <div class="timeline-step">
                <div style="font-size: 2.5rem; margin-bottom: 12px;">📸</div>
                <div style="font-weight: 800; color: #0f172a; font-size: 1.1rem; margin-bottom: 4px;">1. Upload</div>
                <div style="font-size: 0.85rem; color: #64748b; font-weight: 500;">Input Gambar Medis</div>
            </div>
            <div style="color: #cbd5e1; font-weight: bold; font-size: 1.5rem;">→</div>
            <div class="timeline-step">
                <div style="font-size: 2.5rem; margin-bottom: 12px;">🔄</div>
                <div style="font-weight: 800; color: #0f172a; font-size: 1.1rem; margin-bottom: 4px;">2. Preprocessing</div>
                <div style="font-size: 0.85rem; color: #64748b; font-weight: 500;">Resize & Normalisasi</div>
            </div>
            <div style="color: #cbd5e1; font-weight: bold; font-size: 1.5rem;">→</div>
            <div class="timeline-step">
                <div style="font-size: 2.5rem; margin-bottom: 12px;">🧠</div>
                <div style="font-weight: 800; color: #0f172a; font-size: 1.1rem; margin-bottom: 4px;">3. Deep Learning</div>
                <div style="font-size: 0.85rem; color: #64748b; font-weight: 500;">Ekstraksi Fitur (CNN)</div>
            </div>
            <div style="color: #cbd5e1; font-weight: bold; font-size: 1.5rem;">→</div>
            <div class="timeline-step">
                <div style="font-size: 2.5rem; margin-bottom: 12px;">🎯</div>
                <div style="font-weight: 800; color: #0f172a; font-size: 1.1rem; margin-bottom: 4px;">4. Prediksi</div>
                <div style="font-size: 0.85rem; color: #64748b; font-weight: 500;">Klasifikasi Organ</div>
            </div>
            <div style="color: #cbd5e1; font-weight: bold; font-size: 1.5rem;">→</div>
            <div class="timeline-step" style="border-color: #10b981; background: rgba(240, 253, 244, 0.8);">
                <div style="font-size: 2.5rem; margin-bottom: 12px;">📊</div>
                <div style="font-weight: 800; color: #166534; font-size: 1.1rem; margin-bottom: 4px;">5. Analisis Akhir</div>
                <div style="font-size: 0.85rem; color: #15803d; font-weight: 500;">Hasil & Rekomendasi</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # ==========================================
    # SECTION 5: SISTEM ORGAN
    # ==========================================
    st.markdown("<br/><br/><br/><h2 class='dash-title'>🫀 Dukungan Organ & Sistem</h2>", unsafe_allow_html=True)
    organs = [
        ("❤️ Jantung", "Kardiovaskular"), ("🫁 Paru-paru", "Pernapasan"),
        ("🧠 Otak", "Saraf"), ("🩺 Hati", "Pencernaan/Ekskresi"),
        ("🫘 Ginjal", "Ekskresi"), ("🍽 Lambung", "Pencernaan"),
        ("🦠 Usus", "Pencernaan"), ("👁 Mata", "Indera"),
        ("👃 Hidung", "Indera/Pernapasan"), ("🧴 Kulit", "Integumen")
    ]
    
    o_cols = st.columns(5, gap="medium")
    for i, (name, sys) in enumerate(organs):
        with o_cols[i % 5]:
            st.markdown(f"""
                <div class="stat-card" style="padding: 20px 16px; margin-bottom: 16px; border-radius: 16px; background: rgba(255,255,255,0.8); backdrop-filter: blur(10px);">
                    <h4 style="margin: 0; color: #0f172a; font-size: 1.1rem;">{name}</h4>
                    <p style="margin: 6px 0 0 0; color: #64748b; font-size: 0.85rem; font-weight: 500;">{sys}</p>
                    <div style="margin-top: 14px; font-size: 0.75rem; background: linear-gradient(135deg, #e0e7ff 0%, #c7d2fe 100%); color: #4338ca; padding: 6px 12px; border-radius: 8px; display: inline-block; font-weight: 800;">Tersedia ✅</div>
                </div>
            """, unsafe_allow_html=True)

    # ==========================================
    # SECTION 6: TEKNOLOGI
    # ==========================================
    st.markdown("<br/><br/><br/><h2 class='dash-title text-center'>🛠️ Teknologi & Stack</h2>", unsafe_allow_html=True)
    techs = ["🧠 TensorFlow", "🧩 Keras", "👁️ OpenCV", "🔢 NumPy", "👑 Streamlit", "🐍 Python", "📱 MobileNetV2", "🕸️ CNN", "🖼️ Pillow", "📊 Pandas"]
    
    tech_html = "<div style='text-align: center; padding: 20px; max-width: 900px; margin: 0 auto;'>"
    for t in techs:
        tech_html += f"<div class='tech-badge'>{t}</div>"
    tech_html += "</div>"
    st.markdown(tech_html, unsafe_allow_html=True)

    # ==========================================
    # SECTION 7: METRICS & PREVIEWS
    # ==========================================
    st.markdown("<br/><br/><br/><h2 class='dash-title'>🔬 Insight Data & Performa</h2>", unsafe_allow_html=True)
    c_p1, c_p2 = st.columns(2, gap="large")
    
    with c_p1:
        st.markdown("""
            <div class="glass-card">
                <h3 style="color: #0f172a; margin-top: 0; margin-bottom: 20px; display: flex; align-items: center; gap: 12px;">📊 Dataset Overview</h3>
                <ul style="color: #475569; line-height: 2; font-size: 1.05rem; padding-left: 20px; margin: 0;">
                    <li><b>Total Gambar:</b> <span style="color: #0f172a; font-weight: 600;">5,240 Images</span></li>
                    <li><b>Kategori Organ:</b> <span style="color: #0f172a; font-weight: 600;">10 Class (Balanced)</span></li>
                    <li><b>Training Split:</b> <span style="color: #0f172a; font-weight: 600;">80% (4,192 Images)</span></li>
                    <li><b>Validation Split:</b> <span style="color: #0f172a; font-weight: 600;">10% (524 Images)</span></li>
                    <li><b>Testing Split:</b> <span style="color: #0f172a; font-weight: 600;">10% (524 Images)</span></li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
        
    with c_p2:
        st.markdown("""
            <div class="glass-card" style="border-top: 6px solid #10b981;">
                <h3 style="color: #0f172a; margin-top: 0; margin-bottom: 20px; display: flex; align-items: center; gap: 12px;">🎯 Model Performance</h3>
                <ul style="color: #475569; line-height: 2; font-size: 1.05rem; padding-left: 20px; margin: 0;">
                    <li><b>Accuracy:</b> <span style="color: #10b981; font-weight: 800;">95.4%</span></li>
                    <li><b>Precision:</b> <span style="color: #0f172a; font-weight: 600;">94.8%</span></li>
                    <li><b>Recall:</b> <span style="color: #0f172a; font-weight: 600;">95.2%</span></li>
                    <li><b>F1 Score:</b> <span style="color: #0f172a; font-weight: 600;">95.0%</span></li>
                    <li><b>Model Size:</b> <span style="color: #0f172a; font-weight: 600;">~14 MB (Quantized)</span></li>
                </ul>
            </div>
        """, unsafe_allow_html=True)


