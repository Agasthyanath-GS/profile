import streamlit as st
from streamlit_option_menu import option_menu
from streamlit_extras.add_vertical_space import add_vertical_space
import os
import PyPDF2
from dotenv import load_dotenv

# Load environment variables (for OpenAI API Key)
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Agasthyanath GS | AI & ML Engineer",
    page_icon="🤖",
    layout="wide",
)

# Custom CSS for high-end styling
st.markdown("""
<style>
    /* Styling the main container */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        color: #f8fafc;
    }
    
    /* Custom Font (Outfit vibe) */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Card Styles */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 1.5rem;
        transition: all 0.3s ease;
        margin-bottom: 1rem;
    }
    .glass-card:hover {
        transform: translateY(-5px);
        background: rgba(255, 255, 255, 0.07);
        border-color: rgba(59, 130, 246, 0.5);
    }
    
    /* Skill Badges */
    .skill-badge {
        display: inline-block;
        background: linear-gradient(90deg, #3b82f6, #8b5cf6);
        color: white;
        padding: 6px 14px;
        border-radius: 12px;
        margin: 4px;
        font-size: 0.8rem;
        font-weight: 600;
        box-shadow: 0 4px 10px rgba(59, 130, 246, 0.2);
    }
    
    /* Glowing text */
    .glow-text {
        text-shadow: 0 0 15px rgba(59, 130, 246, 0.4);
        background: -webkit-linear-gradient(#60a5fa, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
    }

    /* Gradient Button */
    .stButton>button {
        background: linear-gradient(90deg, #2563eb, #7c3aed);
        color: white;
        border: none;
        padding: 10px 24px;
        border-radius: 12px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 20px rgba(59, 130, 246, 0.5);
    }

    /* Fixed Bot Container */
    .chat-container {
        border-top: 1px solid rgba(255, 255, 255, 0.1);
        padding-top: 2rem;
        margin-top: 4rem;
    }
</style>
""", unsafe_allow_html=True)

# Helper function to read resume only once
@st.cache_data
def get_resume_text():
    pdf_path = "AGASTHYANATH GS_resume.pdf"
    if not os.path.exists(pdf_path):
        return "Resume file 'AGASTHYANATH GS_resume.pdf' not found in workspace."
    
    text = ""
    try:
        with open(pdf_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text()
    except Exception as e:
        return f"Error reading PDF: {e}"
    return text

RESUME_TEXT = get_resume_text()

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.markdown("<h1 style='text-align: center; color: #818cf8; margin-top: -40px;'>AGASTHYANATH GS</h1>", unsafe_allow_html=True)
    st.markdown("<h4 style='text-align: center; opacity: 0.8;'>Sr. AI & ML Engineer</h4>", unsafe_allow_html=True)
    
    add_vertical_space(1)
    
    selected = option_menu(
        menu_title=None,
        options=["About Me", "Skills", "Exp & Projects", "Connect"],
        icons=["person-fill", "cpu-fill", "code-square", "envelope-fill"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"background-color": "rgba(255, 255, 255, 0.02)"},
            "icon": {"color": "#60a5fa", "font-size": "18px"},
            "nav-link": {"font-size": "15px", "text-align": "left", "margin": "4px", "color": "#f1f5f9"},
            "nav-link-selected": {"background-color": "#3b82f6"},
        }
    )
    
    add_vertical_space(4)
    st.markdown("---")
    st.markdown("<p style='text-align: center; opacity: 0.5; font-size: 0.8rem;'>Designed for Elite Recruiters</p>", unsafe_allow_html=True)

# --- ABOUT ME SECTION ---
if selected == "About Me":
    col1, col2 = st.columns([1.5, 1])
    
    with col1:
        st.markdown("<h1 class='glow-text' style='font-size: 4rem;'>Innovating with<br>Intelligence</h1>", unsafe_allow_html=True)
        st.markdown("### Senior Software Engineer @ Quest Global")
        st.info("📍 Kochi, Kerala | 📧 agasthyanathgs@gmail.com")
        
        st.write("""
        With **5 years of experience** building production-grade AI solutions, I specialize in 
        bridging the gap between bleeding-edge research and real-world implementation. 
        From optimizing deep learning models for edge devices to building RAG-based Generative AI 
        architectures, my goal is to deliver efficient, scalable, and high-impact technology.
        """)
        
        # Social Links
        st.markdown("""
        <div style="display: flex; gap: 15px; margin-top: 15px;">
            <a href="https://linkedin.com/in/agasthyanath-gs" target="_blank" style="text-decoration: none;"><span class='skill-badge' style='background: #0077b5;'>LinkedIn</span></a>
            <a href="https://github.com/Agasthyanath-GS" target="_blank" style="text-decoration: none;"><span class='skill-badge' style='background: #333;'>GitHub</span></a>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        if os.path.exists("hero.png"):
            st.image("hero.png", use_container_width=True)
        else:
            st.warning("Hero image not found. Please verify 'hero.png'.")

# --- SKILLS SECTION ---
elif selected == "Skills":
    st.markdown("<h2 class='glow-text'>Technical Arsenal</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        with st.container():
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("### 🧠 AI & Deep Learning")
            skills = ["Gen-AI & RAG", "Transformers", "Computer Vision", "Reinforcement Learning", "NLP", "Transfer Learning", "Model Pruning & Optimization"]
            for s in skills: st.markdown(f"<span class='skill-badge'>{s}</span>", unsafe_allow_html=True)
            st.markdown("### 🛠 Libraries & Frameworks")
            libs = ["PyTorch", "TensorFlow", "Keras", "LangChain", "OpenCV", "Scikit-Learn", "Hugging Face"]
            for l in libs: st.markdown(f"<span class='skill-badge'>{l}</span>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        with st.container():
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("### 💻 Language & Web")
            skills = ["Python", "C", "C++", "Django", "Flask", "JSON", "PyQt", "Qt Designer"]
            for s in skills: st.markdown(f"<span class='skill-badge'>{s}</span>", unsafe_allow_html=True)
            st.markdown("### ☁️ Cloud & Infrastructure")
            cloud = ["AWS (EC2, RDS, SageMaker)", "Azure", "Docker", "FAISS", "Pinecone", "MySQL"]
            for c in cloud: st.markdown(f"<span class='skill-badge'>{c}</span>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

# --- EXPERIENCE & PROJECTS SECTION ---
elif selected == "Exp & Projects":
    st.markdown("<h2 class='glow-text'>Career Odyssey</h2>", unsafe_allow_html=True)
    
    # Timeline
    with st.expander("💼 Senior AI/ML Software Engineer @ Quest Global", expanded=True):
        st.markdown("""
        **Mar 2023 – Present | Kochi**
        - Creating proprietary **Jupyter pipelines** for state-of-the-art models (MobilenetV2, Segformer).
        - Built **RAG-based QA Chatbots** using OpenAI and semantic vector indexing (FAISS).
        - Optimized models for hardware deployment on **RZV2L, RZV2H, and RA8D1** boards.
        """)

    with st.expander("💼 Data Scientist @ Memstech"):
        st.markdown("""
        **Jan 2021 – Mar 2023 | Coimbatore**
        - Developed **Decision Support Systems (DSS)** for vendor prediction.
        - Built **IoT Fault Motor Detection** using sensors and real-time visualization (Grafana).
        - Mask Detection system using **SSD MobileNet v2** with live database uploads.
        """)

    st.markdown("<h2 class='glow-text' style='margin-top: 30px;'>Flagship Projects</h2>", unsafe_allow_html=True)
    pc1, pc2 = st.columns(2)
    with pc1:
        st.markdown("""
        <div class='glass-card'>
            <h4>🤖 RAG QA Bot</h4>
            <p>Built a custom knowledge retrieval system for enterprise documentation using OpenAI GPT-4 and FAISS.</p>
        </div>
        """, unsafe_allow_html=True)
    with pc2:
        st.markdown("""
        <div class='glass-card'>
            <h4>📸 SSD Mask Detector</h4>
            <p>Real-time employee mask compliance system with live monitoring and reporting via Flask APIs.</p>
        </div>
        """, unsafe_allow_html=True)

# --- CONNECT SECTION ---
elif selected == "Connect":
    st.markdown("<h2 class='glow-text'>Get In Touch</h2>", unsafe_allow_html=True)
    col1, col2 = st.columns([1, 1])
    with col1:
        st.write("I am always open to discussing new AI opportunities, collaborations, or tech talks.")
        st.markdown("📧 **Email:** [agasthyanathgs@gmail.com](mailto:agasthyanathgs@gmail.com)")
        st.markdown("📞 **Phone:** +91-9746976252")
        st.markdown("📍 **Location:** Kochi, Kerala, India")
    with col2:
        st.markdown("<div class='glass-card'>Ready to build the future? Send me a message!</div>", unsafe_allow_html=True)
        # Simplified Contact form (UI only)
        st.text_input("Your Name")
        st.text_input("Your Email")
        st.text_area("Message")
        st.button("Send Message (Simulation)")

# --- GLOBAL CHATBOT (FOOTER) ---
st.markdown("<div class='chat-container'></div>", unsafe_allow_html=True)
st.markdown("<h3 class='glow-text'>💬 Chat with my Profile AI</h3>", unsafe_allow_html=True)
st.write("Ask anything about my experience, skills, or projects. This bot is powered by my resume data.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

def generate_ai_response(prompt):
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        import openai
        try:
            client = openai.OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": f"You are a helpful AI recruiter assistant. Answer questions about Agasthyanath GS based ONLY on his resume text: {RESUME_TEXT}. Be professional and highlight his strengths. If the answer isn't in the resume, suggest contacting him directly."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Model Error: {e}. (Ensure your OpenAI API key is valid in the .env file)"
    else:
        # Smart Mock Logic
        p = prompt.lower()
        if "skill" in p or "tech" in p:
            return "Agasthyanath specializes in Python, Gen-AI (RAG), Computer Vision, and Cloud (AWS/Azure). He's proficient in PyTorch, TensorFlow, and LangChain."
        elif "experience" in p or "work" in p:
            return "He has 5 years of experience, currently working as a Senior AI/ML Engineer at Quest Global. Previously, he was a Data Scientist at Memstech."
        elif "contact" in p or "email" in p:
            return "You can reach him at agasthyanathgs@gmail.com or via LinkedIn."
        elif "project" in p:
            return "His key projects include MobilenetV2 pipelines for Quest Global, a RAG-based chatbot, and and IoT Fault Motor Detection system."
        else:
            return "I can tell you about Agasthyanath's skills, professional work experience, or specific past projects. What would you like to know? (Enable OpenAI API for dynamic responses!)"

# Accept user input
if prompt := st.chat_input("Ask me about Agasthyanath's professional background..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        response = generate_ai_response(prompt)
        st.markdown(response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})

