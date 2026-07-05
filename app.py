import streamlit as st
from utils.utils.utils.helper import set_bg
from agent.interview_agent import generate_interview_prep

# 1. Page Configuration
st.set_page_config(
    page_title="AI Interview Preparation Agent",
    page_icon="🤖",
    layout="wide"
)

# 2. Inject Styles and Background Image
set_bg("assets/background.png")

# 3. Sidebar UI
st.sidebar.title("🤖 AI Interview")
effect = st.sidebar.selectbox(
    "Celebration Effect",
    ["Balloons", "Snow"]
)
st.sidebar.info("""
### What You'll Get
✅ Personalized Interview Preparation               
✅ Technical Questions               
✅ HR Questions   
✅ Coding Challenges                
✅ Model Answers           
✅ Interview Tips
""")
st.sidebar.divider()
st.sidebar.caption("👩‍💻 Developed by Gauri")

# 4. Main Page UI
st.title("🎓 AI Interview Mentor")
st.markdown("""
<style>
.badge-container{
    display:flex;
    flex-wrap:wrap;
    gap:12px;
    margin:20px 0 30px 0;
}
.badge{
    background:rgba(255,255,255,0.08);
    border:1px solid rgba(255,255,255,0.15);
    border-radius:25px;
    padding:10px 18px;
    font-size:15px;
    font-weight:600;
    color:white;
    backdrop-filter:blur(10px);
    transition:0.3s;
}
.badge:hover{
    border:1px solid #00d4ff;
    transform:translateY(-2px);
}
</style>
<div class="badge-container">
<div class="badge">✨ Personalized</div>
<div class="badge">🤖 AI Powered</div>
<div class="badge">🎯 Role Specific</div>
<div class="badge">💻 Coding Ready</div>
<div class="badge">💡 Smart Feedback</div>
<div class="badge">⚡ Instant Results</div>
</div>
""", unsafe_allow_html=True)
st.write("Prepare smarter with AI-generated technical questions, HR interviews, coding challenges, model answers, and personalized feedback")
st.subheader("Build Your Interview Profile")
skills = st.text_input("Technical Skills", placeholder="e.g., Python,HTML, SQL, CSS")                        
domain = st.text_input("Target Role / Domain / Interest", placeholder="e.g., AI Engineer, Machine learning, Backend Developer,Web develpoment")
difficulty = st.radio(
    "📈 Experience Level",
    [
        "🟢 Beginner",
        "🟡 Intermediate",
        "🔴 Expert"
    ],
    index=0
)

# 5. Session State Logic
if "answer" not in st.session_state:
    st.session_state.answer = ""

# 6. Button Generation Interface
if st.button("🚀 Start AI Interview"):
    if not skills or not domain:
        st.warning("Please enter both Skills and Domain.")
    else:
        with st.spinner("Generating Interview Preparation..."):
            # Calling the unified functional core from interview_agent.py
            result = generate_interview_prep(skills, domain, difficulty)
            st.session_state.answer = result

            if effect == "Balloons":
                st.balloons()
            else:
                st.snow()

# 7. Display Output
if st.session_state.answer:
    st.success("🎉 Your personalized interview kit is ready!")
    st.markdown(st.session_state.answer)

        