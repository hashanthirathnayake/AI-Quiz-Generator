# 🧠 AI Quiz Generator

An interactive web application that generates custom multiple-choice quizzes on any topic using the **Groq API** and **Streamlit**. Users can customize the topic, number of questions, difficulty level, and AI model, take the quiz directly in the browser, and receive instant grading with explanations.

---

## 🛠️ Tech Stack & Tools Used

* **Python 3.10+** — Core programming language.
* **[Streamlit](https://streamlit.io/)** — Web framework used to build the interactive user interface, sidebar controls, radio-button quiz layout, and session state management.
* **[Groq Python SDK](https://console.groq.com/)** — Connects to Groq's ultra-fast LLM inference API using free-tier models (`openai/gpt-oss-20b`, `openai/gpt-oss-120b`, and `llama-3.3-70b-versatile`).
* **JSON Mode (`response_format={"type": "json_object"}`)** — Enforces structured JSON responses from the LLM so questions, options, answers, and explanations parse reliably.
* **[python-dotenv](https://pypi.org/project/python-dotenv/)** — Loads environment variables (such as `GROQ_API_KEY`) locally from a `.env` file.

## 🔑 Groq API Key Setup

This app uses the **Groq API** to generate quiz questions. Never commit real API keys to this public repository.

### Running Locally or Self-Hosting
1. Get a free API key from the [Groq Console](https://console.groq.com/).
2. Provide it in either way:
   * **Sidebar input:** Paste your key into the **Groq API Key** field in the app sidebar.
   * **Environment / Secrets file:** Set `GROQ_API_KEY` in a local `.env` file or `.streamlit/secrets.toml` (keep both ignored in `.gitignore`).

### Hosted on Streamlit Community Cloud
* The app owner configures `GROQ_API_KEY` inside **Manage app → Settings → Secrets** on Streamlit Community Cloud, or visitors can supply their own Groq API key in the sidebar if no server key is configured.
* 
---

## ✨ Features

* **Custom Quiz Generation:** Enter any topic, select between 2 and 10 questions, and choose a difficulty level (*Easy*, *Medium*, or *Hard*).
* **Free-Tier Model Selection:** Switch between supported Groq models directly from the sidebar.
* **Flexible API Key Handling:** Load your key automatically via a `.env` file or paste it securely into the sidebar password input.
* **Instant Scoring & Explanations:** Submit your answers to see your final score, compare your choices against the correct answers, and read brief explanations for every question.

---

## 📁 Project Structure

```text
ai-quiz-generator/
├── app.py              # Main Streamlit application and Groq API integration
├── requirements.txt    # Python dependencies
├── .env                # (Optional) Local environment variables (do not commit!)
└── README.md           # Project documentation
