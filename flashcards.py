import streamlit as st

from agent import generate_flashcards


# ============================================================
# FLASHCARD UI
# ============================================================

def run_flashcards(
    study_material,
    number=10
):

    st.markdown(
        "## 🃏 AI Flashcards"
    )

    st.caption(
        "Turn your study material into quick revision cards."
    )

    if not study_material:

        st.info(
            "📄 Upload your study PDF from the sidebar "
            "to create flashcards."
        )

        return


    # --------------------------------------------------------
    # SESSION STATE
    # --------------------------------------------------------

    if "flashcards" not in st.session_state:

        st.session_state.flashcards = []

    if "flashcard_index" not in st.session_state:

        st.session_state.flashcard_index = 0

    if "show_answer" not in st.session_state:

        st.session_state.show_answer = False


    # --------------------------------------------------------
    # GENERATE
    # --------------------------------------------------------

    if st.button(
        "✨ Generate Flashcards",
        use_container_width=True
    ):

        with st.spinner(
            "🧠 Creating your flashcards..."
        ):

            cards = generate_flashcards(
                study_material,
                number
            )

        if cards:

            st.session_state.flashcards = cards
            st.session_state.flashcard_index = 0
            st.session_state.show_answer = False

            st.rerun()

        else:

            st.error(
                "Could not create flashcards. "
                "Please try again."
            )


    cards = st.session_state.flashcards

    if not cards:
        return


    # --------------------------------------------------------
    # CURRENT CARD
    # --------------------------------------------------------

    index = st.session_state.flashcard_index

    index = max(
        0,
        min(index, len(cards) - 1)
    )

    card = cards[index]


    st.markdown("---")

    st.markdown(
        f"""
        <div style="
            text-align:center;
            padding:10px;
            color:#64748b;
        ">
        Card {index + 1} of {len(cards)}
        </div>
        """,
        unsafe_allow_html=True
    )


    # --------------------------------------------------------
    # CARD
    # --------------------------------------------------------

    st.markdown(
        f"""
        <div style="
            background:linear-gradient(
                135deg,
                #4f46e5,
                #7c3aed
            );
            color:white;
            padding:45px 30px;
            border-radius:28px;
            text-align:center;
            min-height:220px;
            display:flex;
            flex-direction:column;
            justify-content:center;
            box-shadow:0 20px 45px rgba(79,70,229,.22);
        ">

        <div style="
            font-size:14px;
            opacity:.8;
            margin-bottom:15px;
        ">
        QUESTION
        </div>

        <div style="
            font-size:25px;
            font-weight:800;
        ">
        {card["question"]}
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


    # --------------------------------------------------------
    # SHOW ANSWER
    # --------------------------------------------------------

    st.write("")

    if st.button(
        "👁️ Show Answer",
        use_container_width=True
    ):

        st.session_state.show_answer = True

        st.rerun()


    if st.session_state.show_answer:

        st.success(
            f"💡 **Answer:** {card['answer']}"
        )


    # --------------------------------------------------------
    # NAVIGATION
    # --------------------------------------------------------

    previous, next_card = st.columns(2)


    with previous:

        if st.button(
            "⬅️ Previous",
            use_container_width=True
        ):

            st.session_state.flashcard_index = max(
                0,
                index - 1
            )

            st.session_state.show_answer = False

            st.rerun()


    with next_card:

        if st.button(
            "Next ➡️",
            use_container_width=True
        ):

            st.session_state.flashcard_index = min(
                len(cards) - 1,
                index + 1
            )

            st.session_state.show_answer = False

            st.rerun()