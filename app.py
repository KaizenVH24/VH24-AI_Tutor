import streamlit as st
from engine.profile import create_user, get_user
from engine.adaptive import generate_explanation
from engine.quiz import generate_quiz, evaluate_quiz
from engine.storage import add_result, load_results


st.set_page_config(page_title="AI Tutor", layout="centered")

# Custom styling
st.markdown("""
<style>
body {
    background-color: #0e1117;
}
.stButton>button {
    background-color: #1f77b4;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)


st.title("Adaptive AI Tutor")

if "page" not in st.session_state:
    st.session_state.page = "home"


# ---------------- HOME ----------------
if st.session_state.page == "home":
    st.subheader("Welcome")

    col1, col2 = st.columns(2)

    if col1.button("Create Profile"):
        st.session_state.page = "create"

    if col2.button("Login"):
        st.session_state.page = "login"


# ---------------- CREATE ----------------
elif st.session_state.page == "create":

    st.header("Create Profile")

    name = st.text_input("Name")
    level = st.selectbox("Level", ["Beginner", "Intermediate", "Advanced"])
    style = st.selectbox("Learning Style", ["Visual", "Auditory", "Mixed"])

    if st.button("Create"):
        if name.strip():
            create_user(name, level, style)
            st.success("Profile created")
        else:
            st.warning("Enter name")

    if st.button("Back"):
        st.session_state.page = "home"


# ---------------- LOGIN ----------------
elif st.session_state.page == "login":

    st.header("Login")

    name = st.text_input("Enter name")

    if "user" not in st.session_state:
        st.session_state.user = None

    if st.button("Login"):
        user = get_user(name)
        if user:
            st.session_state.user = user
            st.session_state.page = "dashboard"
        else:
            st.error("User not found")

    if st.button("Back"):
        st.session_state.page = "home"


# ---------------- DASHBOARD ----------------
elif st.session_state.page == "dashboard":

    user = st.session_state.user

    st.write("User:", user["name"])
    st.write("Level:", user["level"])

    col1, col2, col3 = st.columns(3)

    if col1.button("Start Learning"):
        st.session_state.page = "learn"

    if col2.button("History"):
        st.session_state.page = "history"

    if col3.button("Logout"):
        st.session_state.user = None
        st.session_state.page = "home"

# ---------------- LEARN ----------------
elif st.session_state.page == "learn":

    user = st.session_state.user

    topic = st.text_input("Enter topic")

    if st.button("Generate Lesson"):

        results = load_results()

        user_results = [
            r for r in results
            if r["user"] == user["name"] and r["topic"] == topic
        ]

        performance = None
        if user_results:
            last = user_results[-1]
            performance = (last["score"] / last["total"]) * 100

        explanation = generate_explanation(topic, user["level"], performance)

        st.write(explanation)

        st.session_state.quiz = generate_quiz(topic)

    if "quiz" in st.session_state and st.session_state.quiz:

        answers = []

        for i, q in enumerate(st.session_state.quiz):
            ans = st.radio(q["question"], q["options"], key=i)
            answers.append(ans)

        if st.button("Submit Quiz"):

            score = evaluate_quiz(st.session_state.quiz, answers)
            total = len(st.session_state.quiz)

            add_result(user["name"], topic, score, total)

            percent = (score / total) * 100

            st.write(f"Score: {score}/{total}")
            st.write(f"Performance: {percent:.2f}%")

            if percent == 100:
                st.write("Strong understanding of topic.")
            elif percent >= 50:
                st.write("Decent understanding. Can improve.")
            else:
                st.write("Needs revision.")

    if st.button("Back"):
        st.session_state.page = "dashboard"


# ---------------- HISTORY ----------------
elif st.session_state.page == "history":

    results = load_results()

    st.header("History")

    for r in results:
        st.write(f"{r['topic']} | {r['score']}/{r['total']}")

    if st.button("Back"):
        st.session_state.page = "dashboard"


st.markdown("""
---
<center>
    <p> &copy AI Tutor, 2026 </p>
    <p>Project by Vinay Hulsurkar aka VH24 </p>
    <a href="https://github.com/KaizenVH24" target="_blank">GitHub</a>  |
    <a href="mailto:vinayhulsurkar@gmail.com">Email</a>  |
    <a href="https://linkedin.com/in/vinayhulsurkar" target="_blank">LinkedIn</a>
</center>
""", unsafe_allow_html=True)