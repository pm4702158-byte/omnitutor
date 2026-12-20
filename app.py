import streamlit as st
import google.generativeai as genai

# --- Page Config ---
st.set_page_config(
    page_title="OmniTutor AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling for modern look
st.markdown("""
    <style>
    .main-title { font-size: 2.2rem; font-weight: 700; color: #1E88E5; margin-bottom: 0px; }
    .sub-title { font-size: 1rem; color: #6c757d; margin-bottom: 25px; }
    .stButton>button { width: 100%; border-radius: 8px; height: 3em; font-weight: bold; background-color: #1E88E5; color: white; }
    </style>
""", unsafe_allow_html=True)

# --- Sidebar: Settings & Key ---
with st.sidebar:
    st.title("🎓 OmniTutor Settings")
    st.write("Your personal 24/7 AI Teacher & Study Companion.")
    
    # Enter API key (Users can use their own free key)
    user_api_key = st.text_input(
        "Enter Gemini API Key",
        type="password",
        help="Get your free key at https://aistudio.google.com/"
    )
    
    st.info("💡 **100% Free**: No subscription or card needed. Each user provides their free Gemini key.")
    st.markdown("---")
    st.caption("Works on Mobile (iOS/Android) & Desktop (Mac/PC).")

# --- App Header ---
st.markdown('<div class="main-title">🎓 OmniTutor AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Learn anything faster with your personal AI teacher</div>', unsafe_allow_html=True)

if not user_api_key:
    st.warning("👈 Please enter your free Gemini API key in the sidebar to start learning.")
    st.stop()

# Configure AI Model
try:
    genai.configure(api_key=user_api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
except Exception as e:
    st.error(f"Connection Error: {e}")
    st.stop()

# Navigation Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "💡 Concept Explainer", 
    "❓ Step-by-Step Solver", 
    "📝 Practice Quiz", 
    "📅 Study Planner & Flashcards"
])

# --- Tab 1: Concept Explainer ---
with tab1:
    st.subheader("Understand Complex Topics Simply")
    col1, col2 = st.columns(2)
    with col1:
        topic = st.text_input("What do you want to learn?", placeholder="e.g., Photosynthesis, Black Holes, Calculus Integrals")
    with col2:
        level = st.selectbox(
            "Explain level:",
            ["Like I'm 5 Years Old (ELI5)", "Middle/High School Student", "College/University Level", "Practical Real-World Example"]
        )
    
    language = st.selectbox("Language", ["English", "Hindi", "Spanish", "French", "German", "Other"], index=0)
    
    if st.button("Teach Me!", key="btn_explain"):
        if not topic:
            st.error("Please enter a topic.")
        else:
            with st.spinner("Preparing lesson..."):
                prompt = f"""
                Act as an award-winning tutor.
                Explain the topic: '{topic}'
                Target level: {level}
                Language: {language}
                
                Please structure the explanation as follows:
                1. Core Intuition / Simple Analogy (Make it memorable).
                2. Step-by-Step Breakdown of how it works.
                3. A Real-World Example of why it matters.
                4. Common Pitfalls / Misconceptions people usually have.
                5. Quick Summary (1-2 sentences).
                """
                response = model.generate_content(prompt)
                st.markdown(response.text)

# --- Tab 2: Socratic Problem Solver ---
with tab2:
    st.subheader("Solve Problems Step-by-Step")
    problem = st.text_area("Paste your homework question, math problem, or code error:", placeholder="e.g., A train travels 60 miles in 1.5 hours...")
    teaching_style = st.radio(
        "How should the tutor respond?",
        ["Socratic Hint (Guide me so I find the answer)", "Full Step-by-Step Solution with Working"],
        horizontal=True
    )
    
    if st.button("Analyze Problem", key="btn_solve"):
        if not problem:
            st.error("Please enter a problem.")
        else:
            with st.spinner("Analyzing problem..."):
                prompt = f"""
                Act as an expert math, science, and coding tutor.
                Problem: "{problem}"
                Mode: {teaching_style}
                
                Instructions:
                - If 'Socratic Hint': Do NOT reveal the final answer. Ask a guided question or explain the first principle needed to solve it.
                - If 'Full Step-by-Step': Break the solution into clearly numbered steps. Show formulas, calculations, or logic plainly. Conclude with a verification check.
                """
                response = model.generate_content(prompt)
                st.markdown(response.text)

# --- Tab 3: Practice Quiz Generator ---
with tab3:
    st.subheader("Test Your Knowledge")
    quiz_subject = st.text_input("Quiz Subject / Topic:", placeholder="e.g., World War II, Python Loops, Organic Chemistry")
    num_questions = st.slider("Number of Questions", min_value=3, max_value=10, value=5)
    
    if st.button("Generate Quiz", key="btn_quiz"):
        if not quiz_subject:
            st.error("Please enter a subject.")
        else:
            with st.spinner("Generating quiz questions..."):
                prompt = f"""
                Create a {num_questions}-question practice quiz on the topic: '{quiz_subject}'.
                
                For each question:
                - Provide 4 multiple-choice options (A, B, C, D).
                - Hide the correct answer and a brief explanation behind a collapsible/hidden text or list it clearly at the very bottom under 'Answer Key & Explanations'.
                """
                response = model.generate_content(prompt)
                st.markdown(response.text)

# --- Tab 4: Study Roadmap & Flashcards ---
with tab4:
    st.subheader("Study Roadmaps & Quick Flashcards")
    goal = st.text_input("What exam or skill are you preparing for?", placeholder="e.g., SAT Math, Python for Beginners, MCAT Biology")
    time_frame = st.selectbox("Available Preparation Time:", ["3 Days (Cram Session)", "7 Days (Intensive)", "30 Days (Complete Mastery)"])
    
    if st.button("Create Study Plan & Flashcards", key="btn_plan"):
        if not goal:
            st.error("Please specify your goal.")
        else:
            with st.spinner("Building your custom syllabus..."):
                prompt = f"""
                Act as an elite academic coach.
                Goal: '{goal}'
                Timeline: {time_frame}
                
                Output:
                1. A day-by-day Study Roadmap with specific daily objectives and estimated hours.
                2. 5 High-Yield Flashcards (Front: Concept/Question, Back: Concise Answer) covering the most critical concepts.
                3. Active Recall & Revision tips for this subject.
                """
                response = model.generate_content(prompt)
                st.markdown(response.text)
