import streamlit as st
import os

def load_css():
    """
    Load external CSS from styles/style.css securely.
    Ensures styling is injected globally without rendering as text.
    """
    css_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "styles", "style.css")
    
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            css = f.read()
            st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
            
            # Disable Google Translate to prevent React crash (NotFoundError)
            import streamlit.components.v1 as components
            components.html(
                "<script>window.parent.document.documentElement.classList.add('notranslate'); window.parent.document.documentElement.setAttribute('translate', 'no');</script>",
                height=0, width=0
            )
    else:
        st.warning(f"CSS file not found at: {css_path}")
