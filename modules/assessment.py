import streamlit as st
from database.db import save_result

questions = {
    "Arrays": [
        {"question": "What is the index of the first element in an array?", "options": ["0", "1", "-1", "2"], "answer": "0", "concept": "Array Indexing"},
        {"question": "What is the time complexity of accessing an array element by index?", "options": ["O(n)", "O(log n)", "O(1)", "O(n²)"], "answer": "O(1)", "concept": "Array Access"}
    ],
    "Recursion": [
        {"question": "What is the condition that stops a recursive function?", "options": ["Loop condition", "Base case", "Return type", "Variable declaration"], "answer": "Base case", "concept": "Recursion Fundamentals"},
        {"question": "What happens if recursion has no proper base case?", "options": ["It stops automatically", "It returns zero", "It may cause stack overflow", "It becomes a loop"], "answer": "It may cause stack overflow", "concept": "Base Case"}
    ]
}


def show_assessment():
    st.title("📝 DSA Assessment")
    topic = st.selectbox("Select a DSA Topic", list(questions))
    selected = questions[topic]
    st.write("Answer the following questions.")
    with st.form(f"assessment_{topic}"):
        answers = [st.radio(q["question"], q["options"], key=f"{topic}_{i}") for i, q in enumerate(selected)]
        submitted = st.form_submit_button("Submit Assessment")
    if submitted:
        score = 0
        weak_concepts = []
        st.divider()
        st.subheader("Assessment Results")
        for i, q in enumerate(selected):
            if answers[i] == q["answer"]:
                score += 1
                st.success(f"Question {i + 1}: Correct!")
            else:
                weak_concepts.append(q["concept"])
                st.error(f"Question {i + 1}: Incorrect. Correct answer: {q['answer']}")
        st.metric("Your Score", f"{score}/{len(selected)}")
        save_result(topic, score, len(selected), weak_concepts)
        st.success("Your assessment result has been saved!")
