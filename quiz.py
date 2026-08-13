import streamlit as st

from agent import generate_quiz


# ============================================================
# QUIZ UI
# ============================================================

def run_quiz(
    study_material,
    number=10
):

    st.markdown(
        "## 🧠 AI MCQ Quiz"
    )

    st.caption(
        "Test your knowledge using questions generated "
        "from your study material."
    )

    if not study_material:

        st.info(
            "📄 Upload your study PDF from the sidebar "
            "to generate a quiz."
        )

        return

    # --------------------------------------------------------
    # SESSION STATE
    # --------------------------------------------------------

    if "quiz_questions" not in st.session_state:
        st.session_state.quiz_questions = []

    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False

    if "quiz_score" not in st.session_state:
        st.session_state.quiz_score = 0


    # --------------------------------------------------------
    # GENERATE
    # --------------------------------------------------------

    if st.button(
        "🚀 Generate New Quiz",
        use_container_width=True
    ):

        with st.spinner(
            "🤖 Creating your exam quiz..."
        ):

            questions = generate_quiz(
                study_material,
                number
            )

        if questions:

            st.session_state.quiz_questions = questions
            st.session_state.quiz_submitted = False
            st.session_state.quiz_score = 0

            st.rerun()

        else:

            st.error(
                "Could not generate the quiz. "
                "Please try again."
            )


    questions = st.session_state.quiz_questions

    if not questions:
        return


    st.markdown("---")

    st.markdown(
        f"### 📝 {len(questions)} Questions"
    )


    # --------------------------------------------------------
    # QUESTIONS
    # --------------------------------------------------------

    for index, item in enumerate(
        questions
    ):

        st.markdown(
            f"**Q{index + 1}. {item['question']}**"
        )

        st.radio(
            "Choose your answer:",
            item["options"],
            key=f"quiz_answer_{index}",
            index=None
        )

        st.markdown("")


    # --------------------------------------------------------
    # SUBMIT
    # --------------------------------------------------------

    if st.button(
        "✅ Submit Quiz",
        use_container_width=True
    ):

        score = 0

        for index, item in enumerate(
            questions
        ):

            selected = st.session_state.get(
                f"quiz_answer_{index}"
            )

            if selected == item["answer"]:
                score += 1

        st.session_state.quiz_score = score
        st.session_state.quiz_submitted = True

        st.rerun()


    # --------------------------------------------------------
    # RESULT
    # --------------------------------------------------------

    if st.session_state.quiz_submitted:

        score = st.session_state.quiz_score

        total = len(questions)

        percentage = round(
            (score / total) * 100
        )

        st.markdown("---")

        if percentage >= 80:

            st.success(
                f"🏆 Excellent! "
                f"You scored {score}/{total} ({percentage}%)."
            )

        elif percentage >= 50:

            st.warning(
                f"👍 Good job! "
                f"You scored {score}/{total} ({percentage}%)."
            )

        else:

            st.error(
                f"📚 Keep practicing! "
                f"You scored {score}/{total} ({percentage}%)."
            )

        st.progress(
            percentage / 100
        )

        # ----------------------------------------------------
        # EXPLANATIONS
        # ----------------------------------------------------

        st.markdown(
            "### 📖 Answer Review"
        )

        for index, item in enumerate(
            questions
        ):

            selected = st.session_state.get(
                f"quiz_answer_{index}"
            )

            if selected == item["answer"]:

                st.success(
                    f"Q{index + 1}: Correct ✅"
                )

            else:

                st.error(
                    f"Q{index + 1}: "
                    f"Correct answer: "
                    f"{item['answer']}"
                )

            explanation = item.get(
                "explanation",
                ""
            )

            if explanation:

                st.caption(
                    f"💡 {explanation}"
                )