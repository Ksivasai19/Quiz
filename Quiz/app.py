import streamlit as st
import random
import time
import json


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Smart Quiz System",
    page_icon="📚"
)

st.title("📚 Smart Online Quiz System")


# Load questions from JSON file
with open("questions.json", "r") as file:
    questions = json.load(file)

# -----------------------------
# Session State
# -----------------------------

if "started" not in st.session_state:
    st.session_state.started = False

if "quiz" not in st.session_state:
    st.session_state.quiz = []

if "index" not in st.session_state:
    st.session_state.index = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "start_time" not in st.session_state:
    st.session_state.start_time = None



# -----------------------------
# Start Quiz
# -----------------------------

if not st.session_state.started:


    subjects = list(
        set(
            q["subject"]
            for q in questions
        )
    )


    subject = st.selectbox(
        "📖 Select Subject",
        subjects
    )


    no_of_questions = st.slider(
        "Number of Questions",
        1,
        len(questions),
        3
    )


    if st.button("🚀 Start Quiz"):


        selected_questions = [
            q for q in questions
            if q["subject"] == subject
        ]


        random.shuffle(selected_questions)


        st.session_state.quiz = (
            selected_questions[:no_of_questions]
        )


        st.session_state.started = True

        st.session_state.index = 0

        st.session_state.score = 0

        st.session_state.start_time = time.time()


        st.rerun()



# -----------------------------
# Quiz Section
# -----------------------------

else:


    if st.session_state.index < len(
        st.session_state.quiz
    ):


        question = st.session_state.quiz[
            st.session_state.index
        ]


        total = len(
            st.session_state.quiz
        )


        # Timer

        time_limit = 15


        elapsed = int(
            time.time()
            -
            st.session_state.start_time
        )


        remaining = (
            time_limit - elapsed
        )


        if remaining > 0:

            st.warning(
                f"⏳ Time Left : {remaining} seconds"
            )


        else:

            st.error(
                "⏰ Time Over!"
            )


            st.session_state.index += 1

            st.session_state.start_time = time.time()

            st.rerun()



        # Progress

        st.progress(
            st.session_state.index / total
        )


        st.subheader(
            f"Question {st.session_state.index+1}/{total}"
        )


        st.write(
            question["question"]
        )


        answer = st.radio(
            "Select Answer",
            question["options"],
            key=f"option_{st.session_state.index}"
        )


        # Submit

        if st.button(
            "Submit Answer"
        ):


            if answer == question["answer"]:

                st.session_state.score += 1

                st.success(
                    "✅ Correct Answer"
                )


            else:

                st.error(
                    "❌ Wrong Answer"
                )

                st.info(
                    "Correct Answer : "
                    +
                    question["answer"]
                )


            time.sleep(1)


            st.session_state.index += 1


            st.session_state.start_time = time.time()


            st.rerun()



        # Refresh timer every second

        time.sleep(1)

        st.rerun()



    # -----------------------------
    # Result Page
    # -----------------------------

    else:


        st.success(
            "🎉 Quiz Completed"
        )


        total = len(
            st.session_state.quiz
        )


        score = st.session_state.score


        percentage = (
            score / total
        ) * 100


        st.metric(
            "Final Score",
            f"{score}/{total}"
        )


        st.progress(
            percentage / 100
        )


        st.write(
            f"Performance: {percentage:.1f}%"
        )


        if percentage >= 80:

            st.balloons()

            st.success(
                "🏆 Excellent Performance"
            )

        elif percentage >= 50:

            st.info(
                "👍 Good Performance"
            )

        else:

            st.warning(
                "📖 Need More Practice"
            )



        if st.button(
            "🔄 Restart Quiz"
        ):


            st.session_state.started = False

            st.session_state.quiz = []

            st.session_state.index = 0

            st.session_state.score = 0

            st.session_state.start_time = None


            st.rerun()