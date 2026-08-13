import streamlit as st
from datetime import date, timedelta

from agent import generate_study_plan


# ============================================================
# STUDY PLANNER
# ============================================================

def run_study_planner(
    study_material
):

    st.markdown(
        "## 📅 AI Study Planner"
    )

    st.caption(
        "Create a personalized exam preparation schedule "
        "from your study material."
    )


    if not study_material:

        st.info(
            "📄 Upload your study material first."
        )

        return


    # --------------------------------------------------------
    # INPUTS
    # --------------------------------------------------------

    col1, col2 = st.columns(2)


    with col1:

        exam_date = st.date_input(
            "🎯 Exam Date",
            min_value=date.today(),
            value=date.today() + timedelta(days=14)
        )


    with col2:

        daily_hours = st.slider(
            "⏰ Daily Study Hours",
            min_value=1,
            max_value=12,
            value=3
        )


    subjects = st.text_input(
        "📚 Subjects",
        placeholder=(
            "Example: AI, Data Structures, "
            "Mathematics"
        )
    )


    # --------------------------------------------------------
    # GENERATE PLAN
    # --------------------------------------------------------

    if st.button(
        "🚀 Generate My Study Plan",
        use_container_width=True
    ):

        if not subjects.strip():

            st.warning(
                "Please enter your subjects."
            )

            return


        with st.spinner(
            "🤖 AI is creating your study plan..."
        ):

            plan = generate_study_plan(
                study_material=study_material,
                exam_date=exam_date,
                daily_hours=daily_hours,
                subjects=subjects
            )


        if plan:

            st.session_state.study_plan = plan

            st.success(
                "🎉 Study plan created!"
            )

            st.rerun()


    # --------------------------------------------------------
    # DISPLAY
    # --------------------------------------------------------

    plan = st.session_state.get(
        "study_plan"
    )

    if not plan:
        return


    st.markdown("---")


    st.markdown(
        f"""
        <div class="hero">

        <h1>
        {plan.get(
            "plan_title",
            "Your Study Plan"
        )}
        </h1>

        <p>
        {plan.get(
            "strategy",
            "Follow the schedule consistently."
        )}
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )


    # --------------------------------------------------------
    # DAILY PLAN
    # --------------------------------------------------------

    st.markdown(
        "### 📆 Daily Schedule"
    )


    daily_plan = plan.get(
        "daily_plan",
        []
    )


    for index, day in enumerate(
        daily_plan
    ):

        day_name = day.get(
            "day",
            f"Day {index + 1}"
        )

        plan_date = day.get(
            "date",
            ""
        )


        with st.expander(
            f"📅 {day_name} • {plan_date}",
            expanded=index == 0
        ):

            st.markdown(
                f"### ⏰ {day.get('study_time', 'N/A')}"
            )


            st.markdown(
                "#### 📚 Topics"
            )

            for topic in day.get(
                "topics",
                []
            ):

                st.write(
                    f"• {topic}"
                )


            st.markdown(
                "#### ✅ Tasks"
            )

            for task_index, task in enumerate(
                day.get("tasks", [])
            ):

                st.checkbox(
                    task,
                    key=f"planner_{index}_{task_index}"
                )


            st.markdown(
                "#### 🔄 Revision"
            )

            st.write(
                day.get(
                    "revision",
                    "Revision not specified."
                )
            )


            st.markdown(
                "#### 🧠 Quiz"
            )

            st.write(
                day.get(
                    "quiz",
                    "Practice questions"
                )
            )


            st.markdown(
                "#### 🃏 Flashcards"
            )

            st.write(
                day.get(
                    "flashcards",
                    "Review flashcards"
                )
            )


    # --------------------------------------------------------
    # FINAL REVISION
    # --------------------------------------------------------

    final_revision = plan.get(
        "final_revision",
        []
    )


    if final_revision:

        st.markdown(
            "### 🔥 Final Revision"
        )

        for item in final_revision:

            st.write(
                f"✅ {item}"
            )


    # --------------------------------------------------------
    # EXAM TIPS
    # --------------------------------------------------------

    exam_tips = plan.get(
        "exam_tips",
        []
    )


    if exam_tips:

        st.markdown(
            "### 🎯 Exam Tips"
        )

        for tip in exam_tips:

            st.info(
                f"💡 {tip}"
            )