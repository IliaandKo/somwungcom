
import streamlit as st

st.set_page_config(page_title="Somwung Comdesign", layout="centered", initial_sidebar_state="collapsed")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap');

    .main {
        background: linear-gradient(135deg, #ff006e 0%, #8338ec 50%, #3d0d44 100%);
        min-height: 100vh;
        font-family: 'Inter', sans-serif;
    }
    .header-title {
        font-size: 4.8rem;
        font-weight: 900;
        background: linear-gradient(90deg, #ff006e, #ff4d9e, #ff8c00, #ff2a6d);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 3rem 0 1rem;
        letter-spacing: -3px;
        text-shadow: 0 0 40px rgba(255, 0, 110, 0.6);
    }
    .subtitle {
        text-align: center;
        font-size: 1.7rem;
        color: #ffd1e0;
        margin-bottom: 4.5rem;
        opacity: 0.95;
        font-weight: 300;
    }
    .card {
        background: rgba(255, 255, 255, 0.12);
        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
        border-radius: 26px;
        border: 1px solid rgba(255, 50, 120, 0.3);
        padding: 2.8rem;
        margin: 2.8rem 0;
        box-shadow: 0 8px 40px rgba(0, 0, 0, 0.5),
                    0 0 30px rgba(255, 0, 110, 0.2);
        transition: all 0.4s ease;
    }
    .card:hover {
        transform: translateY(-14px);
        box-shadow: 0 30px 60px rgba(255, 0, 80, 0.4),
                    0 0 50px rgba(255, 20, 120, 0.6);
        border: 1px solid rgba(255, 80, 140, 0.6);
    }
    .photo {
        background: linear-gradient(45deg, #ff006e, #ff4d9e, #ff8c00);
        height: 300px;
        border-radius: 20px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.6rem;
        font-weight: bold;
        color: #fff;
        margin: 15px 0;
        box-shadow: 0 0 30px rgba(255, 0, 110, 0.5);
        text-shadow: 0 0 10px #000;
    }
    .contact-bar {
        background: rgba(20, 5, 25, 0.65);
        backdrop-filter: blur(16px);
        padding: 5rem 2rem;
        text-align: center;
        margin-top: 7rem;
        border-top: 1px solid rgba(255, 50, 120, 0.3);
        box-shadow: 0 -10px 40px rgba(255, 0, 110, 0.15);
    }
    .btn {
        display: inline-flex;
        align-items: center;
        gap: 14px;
        padding: 20px 42px;
        margin: 14px;
        border-radius: 50px;
        font-weight: 700;
        font-size: 1.25rem;
        text-decoration: none;
        transition: all 0.4s ease;
        box-shadow: 0 8px 25px rgba(0,0,0,0.4);
    }
    .tg {
        background: linear-gradient(135deg, #ff006e, #e91e63);
        color: white;
        border: 1px solid #ff4d9e;
    }
    .wa {
        background: linear-gradient(135deg, #ff2a6d, #ff6b9d);
        color: white;
        border: 1px solid #ff8c00;
    }
    .line {
        background: linear-gradient(135deg, #ff006e, #c2185b);
        color: white;
        border: 1px solid #ff4d9e;
    }
    .btn:hover {
        transform: scale(1.18) translateY(-5px);
        box-shadow: 0 20px 40px rgba(255, 0, 80, 0.6);
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1 class='header-title'>Somwung Comdesign</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Computer & Accessories • Network • Fiber Optic • CCTV Systems</p>", unsafe_allow_html=True)

# Services
services = [
    ("Computer & Accessories", "Custom PC Assembly • Gaming PCs • Workstations • Laptops • Printers"),
    ("Network Systems", "LAN Cabling • Switches & Routers • Wi-Fi • VLAN • VPN Setup"),
    ("Fiber Optic Installation", "Fiber Optic Cabling • Fusion Splicing • Testing"),
    ("CCTV & Security Systems", "4K-8K IP Cameras • NVR/DVR • Face Detection • Mobile Remote View • Cloud Recording")
]

for title, desc in services:
    with st.container():
        st.markdown(f"""
        <div class='card'>
            <h2 style='background: linear-gradient(90deg,#ff006e,#ff4d9e,#ff8c00);
                       -webkit-background-clip:text;
                       -webkit-text-fill-color:transparent;
                       margin-bottom:0.8rem;
                       font-size:2.4rem;'>
                {title}
            </h2>
            <p style='font-size:1.3rem; color:#ffe0ee; line-height:1.8; opacity:0.95;'>{desc}</p>
        """, unsafe_allow_html=True)

        cols = st.columns(3)
        for col in cols:
            with col:
                st.markdown("<div class='photo'>Photo Placeholder</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# Contact section
st.markdown("""
<div class='contact-bar'>
    <h2 style='color:#ffffff; margin-bottom:2.5rem; font-size:2.8rem;
               text-shadow: 0 0 20px rgba(255,0,110,0.6);'>
        Get in Touch Instantly
    </h2>
    <a href='https://t.me/somwungcomdesign' class='btn tg'>✈️ Telegram</a>
    <a href='https://wa.me/666xxxxxxxxx' class='btn wa'>💬 WhatsApp</a>
    <a href='https://line.me/ti/p/~somwungcomdesign' class='btn line'>💚 LINE</a>
    <p style='margin-top:3rem; color:#ff99cc; font-size:1.2rem; font-weight:500;'>
        Call: 02-xxx-xxxx | LINE ID: @somwung | Open 24/7
    </p>
</div>
""", unsafe_allow_html=True)