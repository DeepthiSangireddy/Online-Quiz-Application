import streamlit as st

st.title(":red[Online Quiz Application]")
st.subheader("Welcome to the Python Quiz!")

# STEP 1: Initialize session state

if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False

# STEP 2: Student Registration

st.header("Student Registration")

name = st.text_input("Enter your Name")
batch = st.text_input("Enter your Batch Number")
enrollment = st.text_input("Enter your Enrollment ID")

# STEP 3: Questions

questions = [
    {
        "question": "1. Which keyword is used to define a function?",
        "options": ["for", "def", "if", "while"],
        "answer": "def"
    },
    {
        "question": "2. Which data type is immutable?",
        "options": ["List", "Dictionary", "Tuple", "Set"],
        "answer": "Tuple"
    },
    {
        "question": "3. What is the output of 10 // 3?",
        "options": ["3.33", "3", "1", "0"],
        "answer": "3"
    },
    {
        "question": "4. Which method adds an element to a list?",
        "options": ["add()", "insert()", "append()", "update()"],
        "answer": "append()"
    },
    {
        "question": "5. Which loop is used to iterate over a sequence?",
        "options": ["if", "for", "break", "else"],
        "answer": "for"
    }
]

# STEP 4: Start Quiz

if st.button("Start Quiz", type="primary", disabled=st.session_state.quiz_started):

    if name.strip() == "" or batch.strip() == "" or enrollment.strip() == "":
        st.warning("Please enter your Name, Batch Number and Enrollment ID!")

    else:
        st.session_state.quiz_started = True
        st.session_state.student_name = name
        st.session_state.batch_number = batch
        st.session_state.enrollment_id = enrollment
        st.rerun()

# STEP 5: Display Questions

if st.session_state.quiz_started:

    st.success("Registration Successful!")

    st.write("Student Name:", st.session_state.student_name)
    st.write("Batch Number:", st.session_state.batch_number)
    st.write("Enrollment ID:", st.session_state.enrollment_id)

    st.header("Answer the Following Questions")

    user_answers = []

    for q in questions:

        st.write(q["question"])

        answer = st.radio(
            "Select your answer:",
            q["options"],
            key=q["question"],
            disabled=st.session_state.quiz_submitted,index=None
        )

        user_answers.append(answer)

    # STEP 6: Submit Quiz

    if st.button(
        "Submit Quiz",
        type="primary",
        disabled=st.session_state.quiz_submitted
    ):

        score = 0

        for i in range(len(questions)):
            if user_answers[i] == questions[i]["answer"]:
                score += 1

        st.session_state.score = score
        st.session_state.user_answers = user_answers
        st.session_state.quiz_submitted = True

        st.rerun()

    # STEP 7: Display Results

    if st.session_state.quiz_submitted:

        score = st.session_state.score
        percentage = (score / len(questions)) * 100

        st.success("Quiz Submitted Successfully!")

        st.header("Student Result")

        st.write("Student Name:", st.session_state.student_name)
        st.write("Batch Number:", st.session_state.batch_number)
        st.write("Enrollment ID:", st.session_state.enrollment_id)

        st.write("Total Questions:", len(questions))
        st.write("Correct Answers:", score)
        st.write("Wrong Answers:", len(questions) - score)

        st.metric("Your Score", f"{score}/{len(questions)}")
        st.metric("Percentage", f"{percentage}%")

        if percentage >= 80:
            st.balloons()
            st.success("Excellent Performance!")

        elif percentage >= 50:
            st.info("Good Attempt! Keep Practicing.")

        else:
            st.error("Keep Learning and Try Again!")

        # STEP 8: Correct and Wrong Answer Review

        st.header("Answer Review")

        for i in range(len(questions)):

            st.write(questions[i]["question"])

            selected = st.session_state.user_answers[i]
            correct = questions[i]["answer"]

            st.write("Your Answer:", selected)
            st.write("Correct Answer:", correct)

            if selected == correct:
                st.success("Correct Answer!")
            else:
                st.error("Wrong Answer!")

            st.divider()
