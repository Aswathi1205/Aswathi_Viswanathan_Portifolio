import streamlit as st
import requests
from streamlit_lottie import st_lottie
from PIL import Image

# --- CONFIG ---
st.set_page_config(page_title="Aswathi Viswanathan | AI Portfolio", page_icon="🤖", layout="wide")

# --- LOAD ASSETS ---
def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("style.css")

# --- ANIMATION ASSETS ---
# Using a more reliable source or handling failure
lottie_url = "https://lottie.host/01c90035-7c09-411a-9690-34861b0c030d/2m72wZ9S6K.json" # Example clear tech animation
lottie_ai = load_lottieurl(lottie_url)

# --- HEADER SECTION ---
with st.container():
    col1, col2 = st.columns([1, 2])
    with col1:
        # Profile Image
        try:
            image = Image.open("profile_pic_cropped.jpg")
            st.image(image, width=250)
        except FileNotFoundError:
            # Fallback to animation if image is missing
            if lottie_ai:
                st_lottie(lottie_ai, height=250, key="profile_anim") 
            else:
                st.warning("Animation could not be loaded.")
        
    with col2:
        st.markdown("<h1 class='gradient-text'>Aswathi Viswanathan</h1>", unsafe_allow_html=True)
        st.subheader("B.Tech AI & ML Student | Exploring AI Projects")
        st.write("""
        Aspiring Engineer specializing in Artificial Intelligence and Machine Learning. 
        Passionate about building smart, impactful technology from real-time web apps to 
        sensor-based systems.
        """)
        # Social Icons
        st.markdown("""
        <div style="display: flex; gap: 20px;">
            <a href="https://www.linkedin.com/in/aswathi-viswanathan" target="_blank">
                <img src="https://img.icons8.com/fluent/48/000000/linkedin.png" width="40" alt="LinkedIn">
            </a>
            <a href="https://github.com/Aswathi1205" target="_blank">
                <img src="https://img.icons8.com/fluent/48/000000/github.png" width="40" alt="GitHub">
            </a>
            <a href="mailto:aswathiswiss12@gmail.com">
                <img src="https://img.icons8.com/fluent/48/000000/mail.png" width="40" alt="Email">
            </a>
        </div>
        """, unsafe_allow_html=True)

        
        # Download Resume Button (Need actual file)
        # with open("resume.pdf", "rb") as pdf_file:
        #     PDFbyte = pdf_file.read()
        # st.download_button(...)

# --- EXPERIENCE SECTION ---
st.markdown("---")
st.markdown("<h2 class='gradient-text'>Professional Experience</h2>", unsafe_allow_html=True)

experience_data = [
    {
        "role": "Infosys Springboard Intern",
        "company": "Infosys",
        "date": "Nov 2026 - Present",
        "desc": "Currently interning at Infosys Springboard , Developing a CNN model for Dieases Detection  in rice and pulse crops."
    },
    
    {
        "role": "AI & Data Analytics Intern",
        "company": "Edunet Foundation",
        "date": "Jan 2025 - Feb 2025",
        "desc": "Developed a CNN model to classify plastic waste with 85% accuracy using transfer learning."
    }
]

for job in experience_data:
    st.markdown(f"""
    <div class="glass-card timeline-item">
        <h3>{job['role']} | <span style="color: var(--secondary-color)">{job['company']}</span></h3>
        <p style="color: #ccc; font-size: 0.9em;">{job['date']}</p>
        <p>{job['desc']}</p>
    </div>
    """, unsafe_allow_html=True)

# --- PROJECTS SECTION ---
st.markdown("---")
st.markdown("<h2 class='gradient-text'>Featured Projects</h2>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="glass-card">
        <h3>🌊 Compact Underwater Sensor Node</h3>
        <p>Raspberry Pi-based system monitoring depth, turbidity, and temperature. 
        Ranked Top 70 globally in PISB Credenz 24.</p>
        <div style="margin-top: 10px;">
            <span class="skill-tag">Raspberry Pi</span>
            <span class="skill-tag">IoT</span>
            <span class="skill-tag">Python</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="glass-card">
        <h3>🏥 Real-Time Doctor Availability App</h3>
        <p>Flask-based web app tracking doctor availability with dynamic updates and secure backend.</p>
        <div style="margin-top: 10px;">
            <span class="skill-tag">Flask</span>
            <span class="skill-tag">Web Dev</span>
            <span class="skill-tag">Python</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="glass-card">
        <h3>♻️ AI Plastic Waste Classifier</h3>
        <p>CNN model classifying plastic waste with 85% accuracy using transfer learning.</p>
        <div style="margin-top: 10px;">
            <span class="skill-tag">Deep Learning</span>
            <span class="skill-tag">CNN</span>
            <span class="skill-tag">TensorFlow</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="glass-card">
        <h3>📰 News Sentiment Analyzer</h3>
        <p>NLP tool analyzing news headlines for tone and sentiment scores in real-time.</p>
        <div style="margin-top: 10px;">
            <span class="skill-tag">NLP</span>
            <span class="skill-tag">Python</span>
            <span class="skill-tag">Web Scraping</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# --- EDUCATION SECTION ---
st.markdown("---")
st.markdown("<h2 class='gradient-text'>Education</h2>", unsafe_allow_html=True)

st.markdown("""
<div class="glass-card">
    <h3>Presidency University Bangalore</h3>
    <p style="font-size: 1.1em;"><strong>B.Tech in Computer Engineering (AI & ML)</strong></p>
    <p style="color: #ccc;">2023 - 2027 | <span style="color: var(--primary-color)">CGPA: 8.9</span></p>
</div>
""", unsafe_allow_html=True)

# --- PUBLICATIONS SECTION ---
st.markdown("---")
st.markdown("<h2 class='gradient-text'>Research Publications</h2>", unsafe_allow_html=True)

st.markdown("""
<div class="glass-card">
    <h3>📄 Multimodal Student Engagement Detection using AI</h3>
    <p>Co-authored research paper published in IEEE conference proceedings.</p>
    <a href="https://ieeexplore.ieee.org/document/11294692" target="_blank" style="text-decoration: none;">
        <button style="background: transparent; border: 1px solid var(--primary-color); color: var(--primary-color); padding: 8px 16px; border-radius: 20px; cursor: pointer; margin-top: 10px;">
            Read Paper ↗
        </button>
    </a>
</div>
""", unsafe_allow_html=True)

# --- SKILLS SECTION ---
st.markdown("---")
st.markdown("<h2 class='gradient-text'>Technical Skills</h2>", unsafe_allow_html=True)

skills = {
    "Languages": ["Python", "C++", "Java", "HTML/CSS", "JavaScript"],
    "Frameworks & Libraries": ["Machine Learning", "Deep Learning", "Flask", "TensorFlow", "Keras", "NumPy", "Pandas"],
    "Tools & Platforms": ["IoT/Embedded", "GenAI", "Prompt Engineering", "IBM Cloud", "Git/GitHub", "Raspberry Pi"]
}

st.markdown("""
<style>
    .skill-col {
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        height: 100%;
    }
</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
columns = [col1, col2, col3]

for i, (category, skill_list) in enumerate(skills.items()):
    with columns[i]:
        st.markdown(f"<div class='skill-col'>", unsafe_allow_html=True)
        st.markdown(f"<h3 style='color: var(--primary-color); text-align: center;'>{category}</h3>", unsafe_allow_html=True)
        st.markdown("<div style='text-align: center; margin-top: 15px;'>", unsafe_allow_html=True)
        for skill in skill_list:
            st.markdown(f'<span class="skill-tag" style="display: inline-block; margin: 5px;">{skill}</span>', unsafe_allow_html=True)
        st.markdown("</div></div>", unsafe_allow_html=True)

# --- CONTACT SECTION ---
st.markdown("---")
st.markdown("<div style='text-align: center; padding: 50px;'>", unsafe_allow_html=True)
st.markdown("<h2 class='gradient-text'>Let's Connect</h2>", unsafe_allow_html=True)
st.write("I'm always open to discussing new projects, creative ideas or opportunities to be part of your visions.")
st.markdown("""
<a href="mailto:aswathiswiss12@gmail.com" style="text-decoration: none;">
    <button style="background: linear-gradient(45deg, #00F2FF, #BD00FF); color: white; border: none; padding: 12px 28px; border-radius: 30px; font-weight: bold; cursor: pointer;">
        Say Hello 👋
    </button>
</a>
""", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)
