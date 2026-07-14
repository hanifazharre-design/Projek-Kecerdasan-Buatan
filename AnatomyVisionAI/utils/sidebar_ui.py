import streamlit as st

def render_custom_sidebar(current_page="Dasbor"):
    """
    Render enterprise medical dashboard sidebar with no emojis.
    """
    
    # --- HEADER ---
    header_html = """
    <div class="sb-header-native">
        <img src="https://cdn-icons-png.flaticon.com/512/3003/3003254.png" alt="Logo">
        <div class="title-wrap">
            <h2>AnatomiVision AI</h2>
            <p>Medical Intelligence Platform</p>
            <div class="sb-badge-native">Professional Edition v1.0</div>
        </div>
    </div>
    """
    
    squashed_header = "".join([line.strip() for line in header_html.split("\n")])
    st.sidebar.markdown(squashed_header, unsafe_allow_html=True)
    
    # --- NAVIGATION RADIO ---
    options = {
        "Dasbor": "Dashboard",
        "Deteksi Organ": "Deteksi Organ AI",
        "Kuis Anatomi": "Kuis Anatomi"
    }
    
    keys = list(options.keys())
    values = list(options.values())
    
    # Find active index
    try:
        index = keys.index(current_page)
    except ValueError:
        index = 0
        
    def on_nav_change():
        selected_val = st.session_state.sidebar_nav
        for k, v in options.items():
            if v == selected_val:
                st.query_params["nav"] = k
                break
                
    st.sidebar.markdown('<div class="nav-label-native">NAVIGASI</div>', unsafe_allow_html=True)
    st.sidebar.radio(
        "\u200b",
        options=values,
        index=index,
        key="sidebar_nav",
        on_change=on_nav_change,
        label_visibility="collapsed"
    )
    
    # --- FOOTER ---
    footer_html = """
    <div style="text-align: center; margin-top: 45vh; padding-bottom: 20px; font-size: 0.8rem; color: #94a3b8; line-height: 1.6;">
        Version 1.0<br/>
        © 2026 AnatomiVision AI<br/>
        Medical Technology Platform
    </div>
    """
    squashed_footer = "".join([line.strip() for line in footer_html.split("\n")])
    st.sidebar.markdown(squashed_footer, unsafe_allow_html=True)
