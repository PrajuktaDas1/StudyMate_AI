import os
import json
import re

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types


# ============================================================
# LOAD ENVIRONMENT
# ============================================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Streamlit Cloud
if not API_KEY:
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except Exception:
        API_KEY = None


# ============================================================
# GEMINI CLIENT
# ============================================================

if not API_KEY:
    client = None
    MODEL_NAME = None
else:
    client = genai.Client(api_key=API_KEY)

    # Use a currently available Flash model.
    # Change ONLY this value if Google changes availability.
    MODEL_NAME = "gemini-3.6-flash"


# ============================================================
# BASIC AI CALL
# ============================================================

def _generate(prompt, temperature=0.2, max_output_tokens=2000):

    if client is None or MODEL_NAME is None:
        raise RuntimeError(
            "Gemini API key is missing. "
            "Add GEMINI_API_KEY to .env or Streamlit Secrets."
        )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature,
            max_output_tokens=max_output_tokens
        )
    )

    text = (response.text or "").strip()

    if not text:
        raise RuntimeError(
            "Gemini returned an empty response."
        )

    return text


# ============================================================
# AI TUTOR
# ============================================================

def ask_study_ai(question, study_material=""):

    question = str(question).strip()

    if not question:
        return "Please enter a question."

    material = str(study_material or "").strip()

    if material:

        material = material[:30000]

        prompt = f"""
You are StudyMate AI, a professional academic tutor.

Answer the student's question using the provided study
material as the primary source.

STUDY MATERIAL:
{material}

STUDENT QUESTION:
{question}

Instructions:

1. Explain clearly.
2. Use simple student-friendly language.
3. If useful, use examples.
4. Use headings and bullet points.
5. Do not invent information that conflicts with the material.
6. If the answer cannot be found in the material, clearly say
   that and then provide a general explanation if appropriate.
"""

    else:

        prompt = f"""
You are StudyMate AI, a professional academic tutor.

Answer this student's question:

{question}

Instructions:

1. Explain clearly.
2. Use simple student-friendly language.
3. Give examples where useful.
4. Use headings and bullet points.
5. Focus on exam preparation.
"""

    try:
        return _generate(
            prompt,
            temperature=0.3,
            max_output_tokens=2500
        )

    except Exception as error:

        return (
            "⚠️ AI Tutor could not answer right now.\n\n"
            f"Error: {error}"
        )


# ============================================================
# JSON CLEANER
# ============================================================

def _clean_json(text):

    text = text.strip()

    text = re.sub(
        r"```json",
        "",
        text,
        flags=re.IGNORECASE
    )

    text = text.replace("```", "").strip()

    return text


# ============================================================
# JSON AI CALL
# ============================================================

def _generate_json(prompt):

    if client is None or MODEL_NAME is None:
        raise RuntimeError(
            "Gemini API key is missing. Add GEMINI_API_KEY to .env or Streamlit Secrets."
        )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.2,
            max_output_tokens=4000
        )
    )

    text = (response.text or "").strip()

    if not text:
        raise RuntimeError(
            "Gemini returned an empty response."
        )

    text = _clean_json(text)

    return json.loads(text)


# ============================================================
# QUIZ GENERATOR
# ============================================================

def generate_quiz(study_material, number=10):

    if not study_material:
        return []

    number = max(1, min(int(number), 30))

    material = study_material[:30000]

    prompt = f"""
You are an expert exam question generator.

Create exactly {number} multiple-choice questions from the
study material below.

STUDY MATERIAL:
{material}

Return ONLY valid JSON.

Required structure:

{{
    "questions": [
        {{
            "question": "Question text",
            "options": [
                "Option A",
                "Option B",
                "Option C",
                "Option D"
            ],
            "answer": "Option A",
            "explanation": "Short explanation"
        }}
    ]
}}

Rules:

1. Exactly {number} questions.
2. Four options per question.
3. Exactly one correct answer.
4. The answer must exactly match one option.
5. Do not invent topics outside the material.
6. Avoid duplicate questions.
7. Questions should be useful for exams.
"""

    try:

        data = _generate_json(prompt)

        questions = data.get(
            "questions",
            []
        )

        valid_questions = []

        for question in questions:

            if not isinstance(question, dict):
                continue

            q = str(
                question.get("question", "")
            ).strip()

            options = question.get(
                "options",
                []
            )

            answer = str(
                question.get("answer", "")
            ).strip()

            explanation = str(
                question.get("explanation", "")
            ).strip()

            if (
                q
                and isinstance(options, list)
                and len(options) == 4
                and answer in options
            ):

                valid_questions.append(
                    {
                        "question": q,
                        "options": [
                            str(x) for x in options
                        ],
                        "answer": answer,
                        "explanation": explanation
                    }
                )

        return valid_questions[:number]

    except Exception as error:

        st.error(
            f"Quiz generation failed: {error}"
        )

        return []


# ============================================================
# FLASHCARD GENERATOR
# ============================================================

def generate_flashcards(study_material, number=10):

    if not study_material:
        return []

    number = max(1, min(int(number), 30))

    material = study_material[:30000]

    prompt = f"""
You are an expert academic flashcard generator.

Create exactly {number} useful flashcards from the study
material below.

STUDY MATERIAL:
{material}

Return ONLY valid JSON.

Required structure:

{{
    "flashcards": [
        {{
            "question": "Question",
            "answer": "Clear answer"
        }}
    ]
}}

Rules:

1. Exactly {number} flashcards.
2. Questions must test important concepts.
3. Answers must be concise but complete.
4. Do not invent information outside the material.
5. Avoid duplicate flashcards.
"""

    try:

        data = _generate_json(prompt)

        cards = data.get(
            "flashcards",
            []
        )

        valid_cards = []

        for card in cards:

            if not isinstance(card, dict):
                continue

            question = str(
                card.get("question", "")
            ).strip()

            answer = str(
                card.get("answer", "")
            ).strip()

            if question and answer:

                valid_cards.append(
                    {
                        "question": question,
                        "answer": answer
                    }
                )

        return valid_cards[:number]

    except Exception as error:

        st.error(
            f"Flashcard generation failed: {error}"
        )

        return []


# ============================================================
# STUDY PLAN GENERATOR
# ============================================================

def generate_study_plan(
    study_material,
    exam_date,
    daily_hours,
    subjects
):

    if not study_material:
        return None

    material = study_material[:30000]

    prompt = f"""
You are an expert academic study planner.

Create a realistic exam preparation plan.

STUDY MATERIAL:
{material}

EXAM DATE:
{exam_date}

DAILY STUDY HOURS:
{daily_hours}

SUBJECTS:
{subjects}

Return ONLY valid JSON.

Required structure:

{{
    "plan_title": "Personalized Study Plan",
    "strategy": "Short strategy",
    "daily_plan": [
        {{
            "day": "Day 1",
            "date": "YYYY-MM-DD",
            "topics": [
                "Topic"
            ],
            "study_time": "2 hours",
            "tasks": [
                "Read topic",
                "Make notes",
                "Practice questions"
            ],
            "revision": "20 minutes",
            "quiz": "10 MCQs",
            "flashcards": "10 cards"
        }}
    ],
    "final_revision": [
        "Revision task"
    ],
    "exam_tips": [
        "Exam tip"
    ]
}}

Rules:

1. Make the workload realistic.
2. Include revision.
3. Include practice questions.
4. Include flashcards.
5. Do not invent chapters outside the material.
6. Every day must have specific tasks.
"""

    try:

        return _generate_json(prompt)

    except Exception as error:

        st.error(
            f"Study Planner failed: {error}"
        )

        return None


# ============================================================
# BACKWARD COMPATIBILITY
# ============================================================

def get_recipe_response(recipe):

    """
    Kept only so an older app.py does not crash.
    This project is primarily a Study AI now.
    """

    return ask_study_ai(
        f"Explain this topic: {recipe}",
        ""
    )