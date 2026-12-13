import json
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(page_title="AI Quiz Generator", page_icon="🧠", layout="centered")
st.title("🧠 AI Quiz Generator")
st.caption("Powered by Groq API")

# Get API key from environment variable or sidebar input
env_key = os.getenv("GROQ_API_KEY", "")
api_key = st.sidebar.text_input("Groq API Key", value=env_key, type="password")

model_name = st.sidebar.selectbox(
    "Model (Free Tier)",
    options=[
        "openai/gpt-oss-20b",
        "openai/gpt-oss-120b",
        "llama-3.3-70b-versatile",
    ],
    index=0,
)

if not api_key:
    st.info("Enter your Groq API key in the sidebar (or set `GROQ_API_KEY` in a `.env` file) to get started.")
    st.stop()

client = Groq(api_key=api_key)

topic = st.text_input("Quiz Topic", placeholder="e.g., Python decorators, Solar System, World War II")
num_questions = st.slider("Number of Questions", min_value=2, max_value=10, value=5)
difficulty = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"], index=1)


def generate_quiz(quiz_topic: str, count: int, level: str, model: str) -> list[dict]:
    prompt = f"""Create a {level.lower()} multiple-choice quiz about "{quiz_topic}" with {count} questions.
Return ONLY valid JSON with this exact structure:
{{
  "questions": [
    {{
      "question": "Question text",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "answer": "Option A",
      "explanation": "Brief explanation of why this answer is correct."
    }}
  ]
}}
Rules:
- Each question must have exactly 4 distinct options.
- "answer" must match one of the 4 strings in "options" verbatim.
"""
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a helpful quiz generator that outputs strictly valid JSON."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.4,
        response_format={"type": "json_object"},
    )
    content = response.choices[0].message.content
    data = json.loads(content)
    return data.get("questions", [])


if "quiz" not in st.session_state:
    st.session_state.quiz = None
if "submitted" not in st.session_state:
    st.session_state.submitted = False

if st.button("Generate Quiz", type="primary"):
    if not topic.strip():
        st.warning("Please enter a quiz topic first.")
    else:
        with st.spinner("Generating questions..."):
            try:
                questions = generate_quiz(topic.strip(), num_questions, difficulty, model_name)
                if not questions:
                    st.error("No questions were returned. Try again.")
                else:
                    st.session_state.quiz = questions
                    st.session_state.submitted = False
            except Exception as exc:
                st.error(f"Error generating quiz: {exc}")

if st.session_state.quiz:
    st.divider()
    user_selections = {}

    for idx, q in enumerate(st.session_state.quiz):
        st.subheader(f"Q{idx + 1}. {q['question']}")
        user_selections[idx] = st.radio(
            "Choose an answer:",
            options=q["options"],
            key=f"q_{idx}",
            index=None,
        )

    if st.button("Submit Quiz"):
        st.session_state.submitted = True

    if st.session_state.submitted:
        score = 0
        total = len(st.session_state.quiz)
        st.divider()
        st.subheader("Results")

        for idx, q in enumerate(st.session_state.quiz):
            chosen = user_selections.get(idx)
            correct = q["answer"]
            if chosen == correct:
                score += 1
                st.success(f"Q{idx + 1}: Correct ({correct})")
            else:
                st.error(f"Q{idx + 1}: Your answer: {chosen or 'None'} | Correct answer: {correct}")
            if q.get("explanation"):
                st.caption(f"Explanation: {q['explanation']}")

        st.markdown(f"### Final Score: **{score} / {total}**")