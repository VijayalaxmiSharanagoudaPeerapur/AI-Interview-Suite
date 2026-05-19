import streamlit as st
#from groq import Groq
import re
import streamlit as st

st.title("App Working")
st.write("Streamlit is running successfully")
# ---------------- CONFIG ----------------
st.set_page_config(page_title="AI Interview Prep Suite", layout="wide")

import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# ---------------- CSS DESIGN ----------------
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        color: #4F8BF9;
    }

    .sub-title {
        text-align: center;
        font-size: 18px;
        color: gray;
    }

    .card {
        background-color: #111827;
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 15px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.3);
    }

    .stButton>button {
        background-color: #4F8BF9;
        color: white;
        border-radius: 10px;
        padding: 10px;
    }

    .stButton>button:hover {
        background-color: #2563eb;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION ----------------
if "scores" not in st.session_state:
    st.session_state.scores = []

if "question" not in st.session_state:
    st.session_state.question = ""

if "answer_history" not in st.session_state:
    st.session_state.answer_history = []

# ---------------- HEADER ----------------
st.markdown("<div class='main-title'>🚀 AI Interview Prep Suite</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>End-to-End AI Career Preparation Platform</div>", unsafe_allow_html=True)
st.divider()

# ---------------- SIDEBAR ----------------
menu = st.sidebar.radio(
    "Select Feature",
    ["📄 Resume Builder", "💡 Interview Q&A", "📚 Study Concepts", "🎤 Mock Interview", "🧠 Skill Gap", "📊 Dashboard"]
)

# ---------------- HELPER FUNCTION ----------------
def get_score(text):
    match = re.search(r"(\d+)\s*/\s*10", text)
    if match:
        return int(match.group(1))
    return None

# ---------------- RESUME BUILDER ----------------
if menu == "📄 Resume Builder":
    st.markdown("## 📄 Resume Builder")

    name = st.text_input("Name")
    education = st.text_area("Education")
    experience = st.text_area("Experience")
    skills = st.text_area("Skills")
    projects = st.text_area("Projects")
    role = st.text_input("Target Role")

    if st.button("✨ Generate Resume + Score"):
        prompt = f"""
        Create ATS resume and also:
        - Give score out of 100
        - Give improvement suggestions

        Name: {name}
        Education: {education}
        Experience: {experience}
        Skills: {skills}
        Projects: {projects}
        Role: {role}
        """

        res = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        output = res.choices[0].message.content
        st.success("Resume Generated!")
        st.write(output)

# ---------------- Q&A ----------------
elif menu == "💡 Interview Q&A":
    st.markdown("## 💡 Interview Practice")

    role = st.text_input("Role")
    level = st.selectbox("Level", ["Beginner", "Intermediate", "Advanced"])

    if st.button("Generate Questions"):
        prompt = f"Generate 5 {level} interview questions for {role}"

        res = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.write(res.choices[0].message.content)
        st.markdown("</div>", unsafe_allow_html=True)

# ---------------- STUDY ----------------
elif menu == "📚 Study Concepts":
    st.markdown("## 📚 Learning Roadmap")

    role = st.text_input("Target Role")

    if st.button("Generate Roadmap"):
        prompt = f"Roadmap for {role}: Beginner → Advanced structured learning path"

        res = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        st.success("Roadmap Ready!")
        st.write(res.choices[0].message.content)

# ---------------- MOCK INTERVIEW (IMPROVED) ----------------
elif menu == "🎤 Mock Interview":
    st.markdown("## 🎤 AI Mock Interview")

    role = st.text_input("Enter Role")

    if st.button("Start Interview"):
        prompt = f"Ask one challenging interview question for {role}"

        res = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        st.session_state.question = res.choices[0].message.content

    if st.session_state.question:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("Question:")
        st.write(st.session_state.question)
        st.markdown("</div>", unsafe_allow_html=True)

        answer = st.text_area("Your Answer")

        if st.button("Submit Answer"):
            prompt = f"""
            Evaluate this answer:

            Answer: {answer}

            Give:
            1. Score out of 10
            2. Feedback
            3. Improvement suggestions
            """

            res = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}]
            )

            result = res.choices[0].message.content
            st.success("Evaluation Done!")
            st.write(result)

            score = get_score(result)
            if score is not None:
                st.session_state.scores.append(score)

            # store history
            st.session_state.answer_history.append({
                "question": st.session_state.question,
                "answer": answer,
                "feedback": result
            })

        # ---------------- ITERATION FEATURE ----------------
        if st.button("🔁 Improve My Answer"):
            improve_prompt = f"""
            Improve this answer based on feedback:

            Question: {st.session_state.question}
            Answer: {answer}

            Give improved version + explanation.
            """

            res = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": improve_prompt}]
            )

            st.info("Improved Answer:")
            st.write(res.choices[0].message.content)

# ---------------- SKILL GAP ----------------
elif menu == "🧠 Skill Gap":
    st.markdown("## 🧠 Skill Analysis")

    text = st.text_area("Paste Resume")

    if st.button("Analyze"):
        prompt = f"""
        Analyze skill gaps and give:
        - Missing skills
        - Priority learning order
        - Improvement suggestions

        Resume: {text}
        """

        res = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        st.info("Analysis Complete")
        st.write(res.choices[0].message.content)

# ---------------- DASHBOARD ----------------
elif menu == "📊 Dashboard":
    st.markdown("## 📊 Performance Dashboard")

    if st.session_state.scores:
        st.line_chart(st.session_state.scores)

        avg = sum(st.session_state.scores) / len(st.session_state.scores)

        st.metric("Average Score", f"{round(avg,1)}/10")

        if avg > 7:
            st.success("🔥 Interview Ready!")
        elif avg > 4:
            st.warning("⚠️ Improving")
        else:
            st.error("❌ Needs Practice")

        st.markdown("### 🧾 Feedback History")
        for i, item in enumerate(st.session_state.answer_history[-5:]):
            st.write(f"Q{i+1}: {item['question']}")
            st.write(item["feedback"])
            st.markdown("---")

    else:
        st.info("No data yet")