import streamlit as st
import random
import time
import pandas as pd
import importlib
from utils.quiz_data import QUIZ_LEVELS, QUIZ_DB
from utils.organ_info import ORGAN_INFO
import utils.sidebar_ui
importlib.reload(utils.sidebar_ui)
from utils.sidebar_ui import render_custom_sidebar
from utils.css_loader import load_css

st.set_page_config(page_title="Kuis Anatomi", page_icon="🧩", layout="wide")

# Load centralized CSS from styles/style.css
load_css()


# ==========================================
# ==========================================
# SIDEBAR (NAVIGASI)
# ==========================================
try:
    nav = st.query_params.get("nav", "Kuis Anatomi")
except AttributeError:
    nav = st.experimental_get_query_params().get("nav", ["Kuis Anatomi"])[0]

if nav != "Kuis Anatomi":
    st.session_state.target_page = nav
    st.switch_page("app.py")

render_custom_sidebar(current_page="Kuis Anatomi")

# ==========================================
# INISIALISASI SESSION STATE
# ==========================================
if 'xp' not in st.session_state: st.session_state.xp = 0
if 'lives' not in st.session_state: st.session_state.lives = 3
if 'hints' not in st.session_state: st.session_state.hints = 3
if 'unlocked_levels' not in st.session_state: st.session_state.unlocked_levels = [1]

if 'quiz_active' not in st.session_state: st.session_state.quiz_active = False
if 'current_level_id' not in st.session_state: st.session_state.current_level_id = None
if 'questions' not in st.session_state: st.session_state.questions = []
if 'q_index' not in st.session_state: st.session_state.q_index = 0
if 'score' not in st.session_state: st.session_state.score = 0
if 'q_start_time' not in st.session_state: st.session_state.q_start_time = 0
if 'hint_used_on_q' not in st.session_state: st.session_state.hint_used_on_q = False
if 'options_shuffled' not in st.session_state: st.session_state.options_shuffled = []
if 'show_explanation' not in st.session_state: st.session_state.show_explanation = False

# ==========================================
# FUNGSI HELPER
# ==========================================
def get_badge(xp):
    if xp >= 500: return "🟪 Anatomy Master"
    if xp >= 300: return "🟦 Expert"
    if xp >= 200: return "🟩 Advanced"
    if xp >= 100: return "🟨 Intermediate"
    if xp >= 50:  return "🟧 Novice"
    return "🟥 Beginner"

def get_grade(accuracy):
    if accuracy >= 95: return "🟪 Anatomy Master (S+)"
    if accuracy >= 85: return "🟦 Expert (A)"
    if accuracy >= 75: return "🟩 Advanced (B)"
    if accuracy >= 60: return "🟨 Intermediate (C)"
    if accuracy >= 40: return "🟧 Novice (D)"
    return "🟥 Beginner (E)"

def start_quiz(level_id):
    st.session_state.current_level_id = level_id
    level_info = next(l for l in QUIZ_LEVELS if l["id"] == level_id)
    
    # Ambil soal dari DB, acak, dan potong sesuai jumlah soal level
    all_q = QUIZ_DB.get(level_id, [])
    random.shuffle(all_q)
    selected_q = all_q[:level_info["jumlah_soal"]]
    
    st.session_state.questions = selected_q
    st.session_state.q_index = 0
    st.session_state.score = 0
    st.session_state.quiz_active = True
    st.session_state.lives = 3 # Reset nyawa setiap mulai
    st.session_state.hint_used_on_q = False
    st.session_state.show_explanation = False
    
    # Set waktu mulai soal pertama
    st.session_state.q_start_time = time.time()
    
    # Acak opsi untuk soal pertama
    _shuffle_current_options()

def _shuffle_current_options():
    if st.session_state.q_index < len(st.session_state.questions):
        q = st.session_state.questions[st.session_state.q_index]
        opts = q["options"].copy()
        random.shuffle(opts)
        st.session_state.options_shuffled = opts

def stop_quiz():
    st.session_state.quiz_active = False

def use_hint():
    if st.session_state.hints > 0 and not st.session_state.hint_used_on_q:
        st.session_state.hints -= 1
        st.session_state.hint_used_on_q = True
        
        # Hapus 2 jawaban salah
        q = st.session_state.questions[st.session_state.q_index]
        correct = q["a"]
        wrongs = [opt for opt in st.session_state.options_shuffled if opt != correct]
        to_remove = random.sample(wrongs, min(2, len(wrongs)))
        
        new_opts = [opt for opt in st.session_state.options_shuffled if opt not in to_remove]
        st.session_state.options_shuffled = new_opts

def check_answer(selected):
    q = st.session_state.questions[st.session_state.q_index]
    correct = q["a"]
    time_taken = time.time() - st.session_state.q_start_time
    
    if selected == correct:
        if time_taken <= 30:
            st.toast("✅ Benar! +10 XP", icon="🔥")
            st.session_state.xp += 10
        else:
            st.toast("⚠️ Benar, tapi lambat (>30 dtk). +5 XP", icon="🐢")
            st.session_state.xp += 5
        st.session_state.score += 1
        
        # Pindah ke soal berikutnya langsung
        st.session_state.q_index += 1
        st.session_state.hint_used_on_q = False
        st.session_state.q_start_time = time.time()
        _shuffle_current_options()
    else:
        st.session_state.lives -= 1
        st.session_state.show_explanation = True

# ==========================================
# RENDER HUD
# ==========================================
hud_html = f"""
<div style="display: flex; justify-content: space-between; align-items: center; background: rgba(255, 255, 255, 0.7); backdrop-filter: blur(16px); padding: 20px 32px; border-radius: 24px; border: 1px solid rgba(255,255,255,1); margin-bottom: 32px; box-shadow: 0 10px 40px -10px rgba(0,0,0,0.05);">
    <div style="display: flex; gap: 40px;">
        <div style="display: flex; flex-direction: column;">
            <span style="font-size: 0.8rem; color: #64748b; font-weight: 700; text-transform: uppercase; letter-spacing: 1px;">Total XP</span>
            <span style="font-size: 1.5rem; color: #4f46e5; font-weight: 800;">⭐ {st.session_state.xp}</span>
        </div>
        <div style="width: 2px; background: linear-gradient(to bottom, transparent, #e2e8f0, transparent);"></div>
        <div style="display: flex; flex-direction: column;">
            <span style="font-size: 0.8rem; color: #64748b; font-weight: 700; text-transform: uppercase; letter-spacing: 1px;">Nyawa</span>
            <span style="font-size: 1.5rem; color: #ef4444; font-weight: 800;">{'❤️' * st.session_state.lives}{'🤍' * (3 - st.session_state.lives)}</span>
        </div>
        <div style="width: 2px; background: linear-gradient(to bottom, transparent, #e2e8f0, transparent);"></div>
        <div style="display: flex; flex-direction: column;">
            <span style="font-size: 0.8rem; color: #64748b; font-weight: 700; text-transform: uppercase; letter-spacing: 1px;">Hint Tersisa</span>
            <span style="font-size: 1.5rem; color: #f59e0b; font-weight: 800;">💡 {st.session_state.hints}</span>
        </div>
    </div>
    <div style="display: flex; align-items: center; gap: 12px; background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%); padding: 12px 24px; border-radius: 50px; border: 1px solid #e2e8f0; box-shadow: inset 0 2px 4px rgba(0,0,0,0.02);">
        <span style="font-size: 0.95rem; color: #475569; font-weight: 700;">Rank:</span>
        <span style="font-size: 1.1rem; color: #0f172a; font-weight: 800;">🏅 {get_badge(st.session_state.xp)}</span>
    </div>
</div>
"""
st.markdown("".join([line.strip() for line in hud_html.split("\n")]), unsafe_allow_html=True)

# ==========================================
# RENDER UTAMA
# ==========================================
if not st.session_state.quiz_active:
    html_peta = """
        <div style="text-align: center; margin-top: 30px; margin-bottom: 40px; padding: 40px; background: rgba(255, 255, 255, 0.6); backdrop-filter: blur(16px); border-radius: 24px; border: 1px solid rgba(255, 255, 255, 0.8); box-shadow: 0 10px 40px -10px rgba(0,0,0,0.06);">
            <div style="font-size: 3rem; margin-bottom: 16px;">🗺️</div>
            <h1 style="color: #0f172a; font-weight: 800; font-size: 2.8rem; margin-bottom: 16px; letter-spacing: -0.03em;">
                Peta <span style="background: -webkit-linear-gradient(135deg, #4f46e5, #0ea5e9); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Kuis Anatomi</span>
            </h1>
            <p style="color: #64748b; font-size: 1.15rem; max-width: 600px; margin: 0 auto; line-height: 1.6;">Selesaikan setiap level untuk membuka tantangan berikutnya! Semakin tinggi level, semakin sulit soalnya.</p>
        </div>
    """
    st.markdown("".join([line.strip() for line in html_peta.split("\n")]), unsafe_allow_html=True)
    
    # Render kotak-kotak level
    cols = st.columns(3)
    for i, level in enumerate(QUIZ_LEVELS):
        col = cols[i % 3]
        lid = level["id"]
        is_unlocked = lid in st.session_state.unlocked_levels
        
        with col:
            css_class = "unlocked" if is_unlocked else "locked"
            icon = "🟢" if lid <= 2 else "🟡" if lid <= 4 else "🟠" if lid <= 6 else "🔴" if lid <= 8 else "🟣" if lid == 9 else "👑"
            
            html_level_card = f"""
                <div class="level-card {css_class}">
                    <h3 style="margin-top:0; font-size: 1.8rem; margin-bottom: 12px;">{icon} Level {lid}</h3>
                    <h4 style="color: #0f172a; font-size: 1.3rem; font-weight: 800; margin-bottom: 12px;">{level['nama']}</h4>
                    <p style="font-size:1rem; color:#475569; margin-bottom:24px; line-height: 1.5;">{level['deskripsi']}</p>
                    <div style="background: rgba(241, 245, 249, 0.8); border-radius: 12px; padding: 10px; font-size: 0.9rem; font-weight: 700; color: #334155; border: 1px solid rgba(226,232,240,1);">
                        {level['jumlah_soal']} Soal | Min. Benar: {level['min_lulus']}
                    </div>
                </div>
            """
            st.markdown("".join([line.strip() for line in html_level_card.split("\n")]), unsafe_allow_html=True)
            
            if is_unlocked:
                if st.button(f"▶️ Mainkan Level {lid}", key=f"btn_play_{lid}", use_container_width=True):
                    start_quiz(lid)
                    st.rerun()
            else:
                st.button("🔒 Terkunci", key=f"btn_lock_{lid}", disabled=True, use_container_width=True)
        st.write("")

else:
    # --- MODE KUIS AKTIF ---
    level_info = next(l for l in QUIZ_LEVELS if l["id"] == st.session_state.current_level_id)
    
    # Cek apakah kuis sudah selesai
    if st.session_state.q_index >= len(st.session_state.questions):
        st.balloons()
        st.title("🎉 Kuis Selesai!")
        
        total_q = len(st.session_state.questions)
        score = st.session_state.score
        accuracy = (score / total_q) * 100
        grade = get_grade(accuracy)
        
        st.markdown(f"### Skor Anda: **{score} / {total_q}** (Akurasi: {accuracy:.0f}%)")
        st.markdown(f"### Predikat: **{grade}**")
        
        if score >= level_info["min_lulus"]:
            st.success("✅ **LULUS!** Anda memenuhi syarat minimum.")
            st.session_state.xp += 50 # Bonus XP Lulus
            
            next_level = st.session_state.current_level_id + 1
            if next_level <= 10 and next_level not in st.session_state.unlocked_levels:
                st.session_state.unlocked_levels.append(next_level)
                st.info(f"🔓 **Level {next_level} Terbuka!**")
        else:
            st.error(f"❌ **GAGAL.** Anda butuh minimal {level_info['min_lulus']} jawaban benar untuk lulus.")
        
        if st.button("⬅️ Kembali ke Peta Kuis"):
            stop_quiz()
            st.rerun()
            
    else:
        # Render Pertanyaan Saat Ini
        q = st.session_state.questions[st.session_state.q_index]
        
        st.subheader(f"Level {level_info['id']}: {level_info['nama']}")
        st.progress(st.session_state.q_index / len(st.session_state.questions), text=f"Pertanyaan {st.session_state.q_index + 1} dari {len(st.session_state.questions)}")
        
        # Tombol Hint & Keluar
        c_hint, c_exit = st.columns([1, 1])
        with c_hint:
            if st.button("💡 Gunakan Hint (Buang 2 Salah)"):
                use_hint()
                st.rerun()
            if st.session_state.hint_used_on_q:
                st.caption(f"Petunjuk: {q.get('hint', 'Tidak ada petunjuk.')}")
        with c_exit:
            if st.button("🚪 Menyerah & Keluar"):
                stop_quiz()
                st.rerun()
                
        st.write("---")
        
        # Tampilkan Gambar jika ada
        if "img" in q:
            st.image(q["img"], width=300)
            
        st.markdown(f"### 📝 {q['q']}")
        st.info("⏳ Ingat: Menjawab lebih dari 30 detik akan mengurangi perolehan XP!")
        
        # Render Pilihan Jawaban atau Penjelasan Jika Salah
        if st.session_state.show_explanation:
            st.error(f"❌ **JAWABAN ANDA SALAH!** Jawaban yang tepat adalah: **{q['a']}**")
            
            organ_name = q.get("organ")
            if organ_name and organ_name in ORGAN_INFO:
                info = ORGAN_INFO[organ_name]
                html_kuis = f"""
<div class="info-card" style="margin-top: 20px; border-top: 6px solid #4f46e5;">
    <p style="color: #94a3b8; font-weight: 700; font-size: 0.85rem; margin-bottom: 4px; text-transform: uppercase; letter-spacing: 0.1em;">Sistem Organ</p>
    <p style="color: #4f46e5; font-weight: 800; font-size: 1.5rem; margin-bottom: 24px;">{info['sistem']}</p>
    <div style="background: rgba(248, 250, 252, 0.8); padding: 24px; border-radius: 16px; border: 1px solid #e2e8f0;">
        <h4 style="color: #0f172a; font-size: 1.15rem; font-weight: 800; margin-top: 0; margin-bottom: 12px; display: flex; align-items: center; gap: 8px;">🩺 Fungsi Biologis</h4>
        <p style="color: #475569; margin-bottom: 0; line-height: 1.7;">{info['fungsi']}</p>
        <div style="height: 1px; background: linear-gradient(90deg, transparent, #cbd5e1, transparent); margin: 24px 0;"></div>
        <h4 style="color: #0f172a; font-size: 1.15rem; font-weight: 800; margin-top: 0; margin-bottom: 12px; display: flex; align-items: center; gap: 8px;">💡 Fakta Medis</h4>
        <p style="color: #475569; margin-bottom: 0; line-height: 1.7; font-style: italic;">"{info['fakta']}"</p>
    </div>
</div>
"""
                st.markdown("".join([line.strip() for line in html_kuis.split("\n")]), unsafe_allow_html=True)
            
            if st.button("Lanjut ke Soal Berikutnya ➡️", use_container_width=True, type="primary"):
                st.session_state.show_explanation = False
                if st.session_state.lives <= 0:
                    st.error("💀 GAME OVER! Nyawa Anda habis.")
                    time.sleep(2)
                    stop_quiz()
                    st.rerun()
                else:
                    st.session_state.q_index += 1
                    st.session_state.hint_used_on_q = False
                    st.session_state.q_start_time = time.time()
                    _shuffle_current_options()
                    st.rerun()
        else:
            st.write("Pilih jawaban yang paling tepat:")
            for opt in st.session_state.options_shuffled:
                if st.button(opt, use_container_width=True, key=f"opt_{opt}"):
                    check_answer(opt)
                    st.rerun()
