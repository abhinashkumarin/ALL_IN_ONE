import streamlit as st
import random
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quiz Dashboard", page_icon="quiz.png")
st.title("Real-World Dashboard + Quiz App")

questions = [
    {"q": "What is the correct file extension for Python files?",
     "options": [".py", ".java", ".txt", ".python"], "answer": ".py"},

    {"q": "Which keyword is used to define a function in Python?",
     "options": ["func", "define", "def", "function"], "answer": "def"},

    {"q": "How do you create a comment in Python?",
     "options": ["// comment", "# comment", "-- comment", "/* comment */"], "answer": "# comment"},

    {"q": "Which data type is used to store text?",
     "options": ["int", "string", "str", "txt"], "answer": "str"},

    {"q": "What is the output of: print(3 + 2)?",
     "options": ["32", "5", "6", "error"], "answer": "5"},

    {"q": "Which collection is ordered and mutable?",
     "options": ["list", "set", "tuple", "dictionary"], "answer": "list"},

    {"q": "How do you start a loop in Python?",
     "options": ["for i in range()", "loop i", "for(i)", "repeat i"], "answer": "for i in range()"},

    {"q": "Which keyword is used to stop a loop?",
     "options": ["exit", "stop", "break", "quit"], "answer": "break"},

    {"q": "What is the output of: len('Hello')?",
     "options": ["4", "5", "6", "error"], "answer": "5"},

    {"q": "What is used to handle exceptions?",
     "options": ["case", "if", "try-except", "while"], "answer": "try-except"},

    {"q": "What is the file extension for Java files?",
     "options": [".py", ".java", ".class", ".jv"], "answer": ".java"},

    {"q": "Which method is the entry point of a Java program?",
     "options": ["run()", "start()", "main()", "execute()"], "answer": "main()"},

    {"q": "Which keyword is used to create a class?",
     "options": ["make", "create", "class", "object"], "answer": "class"},

    {"q": "How do you create a comment in Java?",
     "options": ["# comment", "// comment", "-- comment", "comment//"], "answer": "// comment"},

    {"q": "Which keyword creates a new object?",
     "options": ["create", "new", "obj", "this"], "answer": "new"},

    {"q": "Java is:",
     "options": ["a compiled language", "an interpreted language", "both", "none"], "answer": "both"},

    {"q": "Arrays in Java start at index:",
     "options": ["1", "-1", "0", "any"], "answer": "0"},

    {"q": "Which loop repeats until a condition becomes false?",
     "options": ["if", "switch", "while", "break"], "answer": "while"},

    {"q": "Which data type stores decimal numbers?",
     "options": ["int", "float", "char", "boolean"], "answer": "float"},

    {"q": "What does JVM stand for?",
     "options": ["Java Virtual Machine", "Java Version Manager", "Java Visual Model", "Java Variable Module"],
     "answer": "Java Virtual Machine"},
]



if "user_submitted" not in st.session_state:
    st.session_state.user_submitted = False

st.header("Enter Your Details")

name = st.text_input("Your Name")
age = st.number_input("Your Age", min_value=5, max_value=100, step=1)
course = st.selectbox("Your Course", ["MCA", "BTECH", "BCA"], key="course_select")  

if st.button("Start Quiz"):
    if name.strip() != "":
        st.session_state.user_submitted = True
        st.session_state.user_name = name
        st.session_state.user_age = age
        st.session_state.user_course = course
        st.success("Details saved! Scroll down to start quiz.")
    else:
        st.error("Please enter your name!")

if st.session_state.user_submitted:
    st.success(f"User: {st.session_state.user_name} ✔  | Course: {st.session_state.user_course}")



if st.button("Click ME"):
    st.success("Clicked Button")


st.header("Quiz Section")

if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False

if st.button("Click to Start Quiz"):
    st.session_state.quiz_started = True
    st.session_state.random_questions = random.sample(questions, 10)
    st.session_state.user_answers = {}
    st.session_state.quiz_finished = False


if st.session_state.quiz_started and not st.session_state.get("quiz_finished", False):
    st.subheader("Answer the questions:")

    for i, item in enumerate(st.session_state.random_questions):
        st.session_state.user_answers[i] = st.radio(
            item["q"],
            item["options"],
            index=None,
            key=f"question_{i}"
        )

    if st.button("Submit Quiz"):
        score = 0
        for i, item in enumerate(st.session_state.random_questions):
            if st.session_state.user_answers[i] == item["answer"]:
                score += 1

        st.session_state.score = score
        st.session_state.quiz_finished = True



if st.session_state.get("quiz_finished", False):
    st.success(f"Your Score: {st.session_state.score} / 10")

    correct = st.session_state.score
    wrong = 10 - correct

    st.subheader("Pie Chart: Your Quiz Performance")
    fig, ax = plt.subplots()
    ax.pie([correct, wrong], labels=["Correct", "Wrong"], autopct="%1.1f%%")
    st.pyplot(fig)

    st.subheader("Bar Chart")
    fig2, ax2 = plt.subplots()
    ax2.bar(["Correct", "Wrong"], [correct, wrong])
    ax2.set_ylabel("Count")
    st.pyplot(fig2)