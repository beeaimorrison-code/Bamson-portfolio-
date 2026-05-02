import streamlit as st
import os

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(page_title="Bamson T. Wisdom | Strategic Architect", page_icon="🛡️", layout="wide")

# --- 2. CUSTOM THEME (BLUE & WHITE) ---
st.markdown("""
    <style>
    .stApp {
        background-color: #FFFFFF;
        color: #1A365D; /* Deep Blue Text */
    }
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #F0F4F8;
        border-right: 1px solid #D1D5DB;
    }
    .glass-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 20px;
        padding: 30px;
        transition: 0.4s ease;
        height: 100%;
        box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.05);
    }
    .glass-card:hover {
        border: 1px solid #2B6CB0; /* Corporate Blue */
        box-shadow: 0px 10px 15px rgba(43, 108, 176, 0.1);
    }
    .hero-text {
        font-weight: 800;
        color: #2B6CB0;
    }
    .process-step {
        color: #2B6CB0;
        font-weight: bold;
        font-size: 1.3rem;
        margin-bottom: 5px;
    }
    hr {
        border-top: 1px solid #E2E8F0;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. SIDEBAR / DP LOGIC (SMART SEARCH) ---
with st.sidebar:
    st.markdown("<h3 style='color: #2B6CB0;'>Digital Identity</h3>", unsafe_allow_html=True)
    
    # Smart search for DP (PNG, JPG, or JPEG)
    if os.path.exists("profile.png"):
        st.image("profile.png", use_container_width=True)
    elif os.path.exists("profile.jpg"):
        st.image("profile.jpg", use_container_width=True)
    elif os.path.exists("profile.jpeg"):
        st.image("profile.jpeg", use_container_width=True)
    else:
        st.warning("DP Not Found. Upload 'profile.jpg' or 'profile.png' to GitHub.")
    
    st.markdown("---")
    st.markdown("🟢 **Currently Available**")
    st.caption("Strategic Consultancy & Project Execution.")
    st.divider()
    
    st.markdown("<h4 style='color: #2B6CB0;'>The Philosophy</h4>", unsafe_allow_html=True)
    st.write("Ensuring that technical systems don't just function—they command attention and deliver results.")

# --- 4. HERO SECTION ---
col_h1, col_h2 = st.columns([2, 1])

with col_h1:
    st.markdown('<h1 class="hero-text" style="font-size: 4rem; margin-bottom:0;">BAMSON T. WISDOM</h1>', unsafe_allow_html=True)
    st.markdown('<h3 style="color: #4A5568; margin-top:0;">Technical Rigor & Creative Conversion</h3>', unsafe_allow_html=True)
    st.write("---")
    st.markdown(f"""
        <p style="font-size: 1.2rem; line-height: 1.6; font-style: italic; color: #4A5568;">
            "My approach aligns the rigors of standard academic research with the unique requirements 
            of specific projects. I provide strategic support for M.Sc. and B.Sc. candidates, 
            ensuring that theses, dissertations, and high-level technical assignments meet 
            institutional demands while maintaining the creative edge of the project's vision."
        </p>
    """, unsafe_allow_html=True)

# --- 5. THE THREE CORE PILLARS ---
st.write("##")
p1, p2, p3 = st.columns(3)

with p1:
    st.markdown("""<div class="glass-card">
        <h3 style="color: #2B6CB0;">🎓 Academic Rigor</h3>
        <p>Strategic guidance for high-stakes research. Aligning unique project visions with the strict demands of institutional boards.</p>
    </div>""", unsafe_allow_html=True)

with p2:
    st.markdown("""<div class="glass-card">
        <h3 style="color: #2B6CB0;">✍️ Direct-Response</h3>
        <p>Engineering communication frameworks and video scripts for health, tech, and lifestyle brands that trigger action.</p>
    </div>""", unsafe_allow_html=True)

with p3:
    st.markdown("""<div class="glass-card">
        <h3 style="color: #2B6CB0;">📈 Systematic SEO</h3>
        <p>Data-driven visibility. Crafting metadata architecture that ensures visionary content is discovered, ranked, and valued.</p>
    </div>""", unsafe_allow_html=True)

# --- 6. THE METHODOLOGY ---
st.write("##")
st.write("---")
st.markdown("<h2 style='color: #2B6CB0;'>The Methodology</h2>", unsafe_allow_html=True)
m1, m2, m3 = st.columns(3)

with m1:
    st.markdown('<p class="process-step">01. Discovery</p>', unsafe_allow_html=True)
    st.write("Mapping the rigors of your specific academic or brand requirements to establish a solid foundation.")

with m2:
    st.markdown('<p class="process-step">02. Engineering</p>', unsafe_allow_html=True)
    st.write("Building the system with technical precision and architectural integrity.")

with m3:
    st.markdown('<p class="process-step">03. Calibration</p>', unsafe_allow_html=True)
    st.write("Final optimization for institutional defense or global search engine visibility.")

# --- 7. CONNECT HUB (Direct Contact Section) ---
st.write("##")
st.write("---")
st.markdown("<h2 style='text-align: center; color: #2B6CB0;'>Get In Touch</h2>", unsafe_allow_html=True)

# Centering the contact buttons
c1, c2, c3, c4, c5 = st.columns([1, 1, 1, 1, 1])

with c2:
    st.markdown("""
        <div style="text-align: center;">
            <a href="mailto:BamsonTWisdom@gmail.com" target="_blank">
                <img src="https://img.icons8.com/ios-filled/50/2B6CB0/gmail.png" width="45">
                <p style="color: #2B6CB0; font-size: 0.9rem; margin-top: 5px; font-weight: bold;">Email</p>
            </a>
        </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown("""
        <div style="text-align: center;">
            <a href="https://wa.me/2348062101456" target="_blank">
                <img src="https://img.icons8.com/ios-filled/50/25d366/whatsapp.png" width="45">
                <p style="color: #25d366; font-size: 0.9rem; margin-top: 5px; font-weight: bold;">WhatsApp</p>
            </a>
        </div>
    """, unsafe_allow_html=True)

# --- 8. FINAL FOOTER ---
st.write("##")
st.markdown("<p style='text-align: center; color: #A0AEC0; margin-top: 50px;'>© 2026 Bamson T. Wisdom | Strategic Execution</p>", unsafe_allow_html=True)
