import streamlit as st
from auth import show_auth_page
from agent import ask_study_ai
from pdf_reader import extract_pdf_text
from quiz import run_quiz
from flashcards import run_flashcards
from study_planner import run_study_planner


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None


if not st.session_state.logged_in:
    show_auth_page()
    st.stop()


# ============================================================
# PROFESSIONAL CSS
# ============================================================

st.markdown("""
<style>

/* ==========================================================
   GLOBAL
   ========================================================== */

.stApp {
    background:
        radial-gradient(
            circle at 10% 10%,
            rgba(99, 102, 241, 0.12),
            transparent 30%
        ),
        radial-gradient(
            circle at 90% 20%,
            rgba(139, 92, 246, 0.10),
            transparent 30%
        ),
        linear-gradient(
            135deg,
            #f8faff 0%,
            #f5f3ff 50%,
            #eef6ff 100%
        );
}


/* ==========================================================
   REMOVE STREAMLIT DEFAULT TOP SPACE
   ========================================================== */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}


/* ==========================================================
   BRAND
   ========================================================== */

.brand {
    text-align: center;
    padding: 25px 20px 30px;
    animation: fadeDown 0.8s ease;
}

.brand-icon {
    width: 82px;
    height: 82px;
    margin: 0 auto 15px auto;

    display: flex;
    align-items: center;
    justify-content: center;

    font-size: 43px;

    border-radius: 24px;

    background:
        linear-gradient(
            135deg,
            #4f46e5,
            #7c3aed
        );

    box-shadow:
        0 18px 40px rgba(79, 70, 229, 0.25);

    animation: floatIcon 3s ease-in-out infinite;
}

.brand-title {
    font-size: 46px;
    font-weight: 900;

    letter-spacing: -1.8px;

    background:
        linear-gradient(
            90deg,
            #4f46e5,
            #7c3aed,
            #2563eb
        );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.brand-subtitle {
    margin-top: 8px;

    font-size: 17px;
    font-weight: 500;

    color: #64748b;

    letter-spacing: 0.2px;
}


/* ==========================================================
   HERO
   ========================================================== */

.hero-card {
    position: relative;

    padding: 35px;

    border-radius: 28px;

    background:
        rgba(255, 255, 255, 0.72);

    border:
        1px solid rgba(255, 255, 255, 0.9);

    box-shadow:
        0 20px 60px rgba(30, 41, 59, 0.08);

    backdrop-filter: blur(18px);

    margin-bottom: 25px;

    animation: fadeUp 0.8s ease;
}

.hero-title {
    font-size: 34px;
    font-weight: 850;
    color: #111827;
    margin-bottom: 8px;
}

.hero-text {
    font-size: 17px;
    color: #64748b;
    line-height: 1.7;
}


/* ==========================================================
   FEATURE CARDS
   ========================================================== */

.feature-card {
    padding: 25px;

    min-height: 155px;

    border-radius: 24px;

    background:
        rgba(255, 255, 255, 0.78);

    border:
        1px solid rgba(255, 255, 255, 0.95);

    box-shadow:
        0 15px 45px rgba(30, 41, 59, 0.07);

    backdrop-filter: blur(16px);

    transition:
        transform 0.25s ease,
        box-shadow 0.25s ease;

    animation: fadeUp 0.7s ease;
}

.feature-card:hover {
    transform: translateY(-7px);

    box-shadow:
        0 25px 55px rgba(79, 70, 229, 0.14);
}

.feature-icon {
    font-size: 32px;
    margin-bottom: 10px;
}

.feature-title {
    font-size: 19px;
    font-weight: 750;
    color: #111827;
}

.feature-text {
    font-size: 14px;
    color: #64748b;
    margin-top: 5px;
}


/* ==========================================================
   CHAT CARD
   ========================================================== */

.chat-card {
    padding: 25px;

    border-radius: 26px;

    background:
        rgba(255, 255, 255, 0.82);

    box-shadow:
        0 20px 55px rgba(30, 41, 59, 0.08);

    border:
        1px solid rgba(255, 255, 255, 0.95);

    backdrop-filter: blur(18px);

    margin-top: 20px;
}


/* ==========================================================
   BUTTONS
   ========================================================== */

.stButton > button {
    border: none;

    border-radius: 14px;

    padding: 0.7rem 1.2rem;

    font-weight: 700;

    background:
        linear-gradient(
            135deg,
            #4f46e5,
            #7c3aed
        );

    color: white;

    box-shadow:
        0 8px 20px rgba(79, 70, 229, 0.20);

    transition:
        transform 0.2s ease,
        box-shadow 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);

    box-shadow:
        0 14px 30px rgba(79, 70, 229, 0.28);
}


/* ==========================================================
   INPUTS
   ========================================================== */

.stTextInput input,
.stTextArea textarea {
    border-radius: 15px !important;

    border:
        1px solid #e2e8f0 !important;

    background:
        rgba(255, 255, 255, 0.85) !important;

    padding: 14px !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border:
        1px solid #6366f1 !important;

    box-shadow:
        0 0 0 3px rgba(99, 102, 241, 0.12) !important;
}


/* ==========================================================
   SIDEBAR
   ========================================================== */
from auth import logout_user
st.markdown("---")

user = st.session_state.get("user")

if user:

    st.caption(
        f"👤 {user.email}"
    )

    if st.button(
        "🚪 Logout",
        use_container_width=True
    ):

        logout_user()
section[data-testid="stSidebar"] {
    background:
        linear-gradient(
            180deg,
            #111827 0%,
            #1e1b4b 100%
        );
}

section[data-testid="stSidebar"] * {
    color: white;
}


/* ==========================================================
   ANIMATIONS
   ========================================================== */

@keyframes fadeDown {

    from {
        opacity: 0;
        transform: translateY(-20px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}


@keyframes fadeUp {

    from {
        opacity: 0;
        transform: translateY(20px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}


@keyframes floatIcon {

    0% {
        transform: translateY(0px);
    }

    50% {
        transform: translateY(-8px);
    }

    100% {
        transform: translateY(0px);
    }
}


/* ==========================================================
   MOBILE
   ========================================================== */

@media (max-width: 768px) {

    .brand-title {
        font-size: 34px;
    }

    .brand-subtitle {
        font-size: 14px;
    }

    .hero-title {
        font-size: 27px;
    }

    .hero-card {
        padding: 25px;
    }

}

</style>
""", unsafe_allow_html=True)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div style="
            text-align:center;
            padding:15px 5px 25px;
        ">

            <div style="
                font-size:42px;
            ">
                🎓
            </div>

            <div style="
                font-size:23px;
                font-weight:800;
            ">
                StudyMate AI
            </div>

            <div style="
                font-size:13px;
                opacity:.7;
                margin-top:5px;
            ">
                Your AI Study Companion
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "💬 AI Tutor",
            "📄 PDF Study",
            "🧠 Quiz",
            "🃏 Flashcards",
            "📅 Study Planner"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.caption(
        "✨ Learn smarter. Prepare better."
    )


# ============================================================
# BRAND HEADER
# ============================================================

st.markdown("""
<div class="brand">

    <div class="brand-icon">
        🎓
    </div>

    <div class="brand-title">
        StudyMate AI
    </div>

    <div class="brand-subtitle">
        Learn smarter. Prepare better. Score higher.
    </div>

</div>
""", unsafe_allow_html=True)


# ============================================================
# PDF UPLOAD
# ============================================================

with st.sidebar:

    st.markdown("### 📄 Study Material")

    uploaded_file = st.file_uploader(
        "Upload your PDF",
        type=["pdf"],
        help="Upload your notes, textbook or syllabus PDF."
    )


# ============================================================
# EXTRACT PDF
# ============================================================

study_material = ""

if uploaded_file:

    with st.spinner(
        "📖 Reading your PDF..."
    ):

        study_material = extract_pdf_text(
            uploaded_file
        )

    if study_material.startswith(
        "PDF Error:"
    ):

        st.sidebar.error(
            study_material
        )

    else:

        st.sidebar.success(
            "✅ PDF loaded successfully"
        )


# ============================================================
# DASHBOARD
# ============================================================

if page == "🏠 Dashboard":

    st.markdown("""
    <div class="hero-card">

        <div class="hero-title">
            👋 Welcome to your AI Study Space
        </div>

        <div class="hero-text">
            Ask questions, upload study materials,
            generate quizzes, create flashcards and
            build personalized study plans — all in one place.
        </div>

    </div>
    """, unsafe_allow_html=True)


    st.markdown("### 🚀 What can I help you with?")


    col1, col2, col3 = st.columns(3)


    with col1:

        st.markdown("""
        <div class="feature-card">

            <div class="feature-icon">
                💬
            </div>

            <div class="feature-title">
                AI Tutor
            </div>

            <div class="feature-text">
                Ask anything and get clear,
                student-friendly explanations.
            </div>

        </div>
        """, unsafe_allow_html=True)


    with col2:

        st.markdown("""
        <div class="feature-card">

            <div class="feature-icon">
                🧠
            </div>

            <div class="feature-title">
                Smart Quiz
            </div>

            <div class="feature-text">
                Generate exam-style MCQs
                from your study material.
            </div>

        </div>
        """, unsafe_allow_html=True)


    with col3:

        st.markdown("""
        <div class="feature-card">

            <div class="feature-icon">
                🃏
            </div>

            <div class="feature-title">
                Flashcards
            </div>

            <div class="feature-text">
                Turn difficult topics into
                easy revision cards.
            </div>

        </div>
        """, unsafe_allow_html=True)


    # --------------------------------------------------------
    # MAIN CHAT
    # --------------------------------------------------------

    st.markdown("""
    <div class="chat-card">

        <h2>
            🤖 Ask StudyMate AI
        </h2>

        <p style="
            color:#64748b;
        ">
            Your personal AI academic assistant.
        </p>

    </div>
    """, unsafe_allow_html=True)


    question = st.chat_input(
        "Ask me anything about your studies..."
    )


    if question:

        with st.chat_message("user"):

            st.write(question)


        with st.chat_message(
            "assistant",
            avatar="🎓"
        ):

            with st.spinner(
                "Thinking..."
            ):

                answer = ask_study_ai(
                    question,
                    study_material
                )

            st.markdown(answer)


# ============================================================
# AI TUTOR
# ============================================================

elif page == "💬 AI Tutor":

    st.markdown("""
    <div class="hero-card">

        <div class="hero-title">
            💬 AI Tutor
        </div>

        <div class="hero-text">
            Ask questions and get personalized
            explanations from StudyMate AI.
        </div>

    </div>
    """, unsafe_allow_html=True)


    question = st.chat_input(
        "Ask your study question..."
    )


    if question:

        with st.chat_message(
            "user"
        ):

            st.write(question)


        with st.chat_message(
            "assistant",
            avatar="🎓"
        ):

            with st.spinner(
                "🤖 StudyMate is thinking..."
            ):

                answer = ask_study_ai(
                    question,
                    study_material
                )

            st.markdown(answer)


# ============================================================
# PDF STUDY
# ============================================================

elif page == "📄 PDF Study":

    st.markdown("""
    <div class="hero-card">

        <div class="hero-title">
            📄 Study from your PDF
        </div>

        <div class="hero-text">
            Upload your notes or textbook and let
            StudyMate AI understand the material.
        </div>

    </div>
    """, unsafe_allow_html=True)


    if uploaded_file:

        st.success(
            f"✅ {uploaded_file.name} is ready"
        )

        if study_material:

            word_count = len(
                study_material.split()
            )

            st.metric(
                "📚 Words extracted",
                f"{word_count:,}"
            )

            with st.expander(
                "👁️ Preview extracted text"
            ):

                st.text(
                    study_material[:5000]
                )

    else:

        st.info(
            "👈 Upload a PDF from the sidebar to begin."
        )


# ============================================================
# QUIZ
# ============================================================

elif page == "🧠 Quiz":

    run_quiz(
        study_material,
        10
    )


# ============================================================
# FLASHCARDS
# ============================================================

elif page == "🃏 Flashcards":

    run_flashcards(
        study_material,
        10
    )


# ============================================================
# STUDY PLANNER
# ============================================================

elif page == "📅 Study Planner":

    run_study_planner(
        study_material
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div style="
    text-align:center;
    padding:40px 10px 10px;
    color:#94a3b8;
    font-size:13px;
">

    🎓 StudyMate AI
    <br>
    Learn smarter • Prepare better • Score higher

</div>
""", unsafe_allow_html=True)