import pandas as pd
import streamlit as st

from database.db import (
    init_db, get_results, get_code_results, save_code_result, is_public_mode
)
from modules.assessment import show_assessment
from modules.code_evaluator import evaluate_cpp
from modules.gap_analyzer import analyze_gaps
from modules.problem_library import problems
from modules.recommender import get_recommendations
from modules.roadmap import generate_roadmap

st.set_page_config(
    page_title="SkillGap AI | DSA Learning Companion",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

PUBLIC_MODE = is_public_mode()
init_db()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
:root { --sg-bg:#f5f7fb; --sg-ink:#172033; --sg-muted:#68758b; --sg-primary:#6257e8; --sg-cyan:#18a6a6; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background:linear-gradient(180deg,#f7f8ff 0%,#f7f9fc 42%,#f5f7fb 100%); color:var(--sg-ink); }
.block-container { padding-top:2.0rem; padding-bottom:3rem; max-width:1200px; }
h1,h2,h3 { font-family:'Space Grotesk',sans-serif !important; letter-spacing:-.035em; color:#18223a; }
h1 { font-weight:700 !important; }
[data-testid="stSidebar"] { background:linear-gradient(180deg,#171b35 0%,#24254b 100%); border-right:0; }
[data-testid="stSidebar"] * { color:#f4f5ff !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { background:rgba(255,255,255,.055); border:1px solid rgba(255,255,255,.07); border-radius:12px; padding:9px 12px; margin:4px 0; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background:rgba(255,255,255,.13); }
[data-testid="stMetric"] { background:#fff; border:1px solid #e8ebf4; padding:18px 20px; border-radius:18px; box-shadow:0 7px 24px rgba(27,38,75,.045); }
[data-testid="stMetricLabel"] { color:#738099 !important; font-weight:600; }
[data-testid="stMetricValue"] { color:#1d2741 !important; font-family:'Space Grotesk',sans-serif; }
.stButton > button, .stFormSubmitButton > button { border-radius:12px; border:0; background:linear-gradient(100deg,#6257e8,#8472f2); color:white; font-weight:700; padding:.62rem 1.05rem; box-shadow:0 7px 16px rgba(98,87,232,.17); }
.stButton > button:hover, .stFormSubmitButton > button:hover { border:0; color:white; filter:brightness(1.05); }
.stTextArea textarea, .stSelectbox div[data-baseweb="select"] > div { border-radius:12px; }
[data-testid="stExpander"] { background:#fff; border:1px solid #e8ebf4; border-radius:14px; }
[data-testid="stDataFrame"] { border:1px solid #e8ebf4; border-radius:14px; overflow:hidden; }
hr { border-color:#e7eaf2; }
.sg-hero { background:radial-gradient(circle at 88% 12%,rgba(255,255,255,.2),transparent 26%),linear-gradient(115deg,#252a58 0%,#5146bd 55%,#7468e9 100%); color:#fff; padding:32px 34px; border-radius:24px; margin:0 0 24px 0; box-shadow:0 16px 38px rgba(54,54,132,.16); }
.sg-hero h1 { color:#fff !important; font-size:2.25rem; margin:0 0 8px 0; }
.sg-hero p { color:rgba(255,255,255,.84); font-size:1rem; margin:0; max-width:720px; }
.sg-eyebrow { color:#c8c5ff; font-size:.76rem; font-weight:800; letter-spacing:.14em; text-transform:uppercase; margin-bottom:10px; }
.sg-section { color:#6e65d9; font-size:.76rem; font-weight:800; letter-spacing:.12em; text-transform:uppercase; margin:8px 0 5px; }
.sg-card { background:#fff; border:1px solid #e8ebf4; border-radius:18px; padding:20px 21px; height:100%; box-shadow:0 7px 24px rgba(27,38,75,.04); }
.sg-card h3 { font-size:1.08rem; margin:0 0 8px; }
.sg-card p { color:#6d7890; font-size:.92rem; line-height:1.55; margin:0; }
.sg-pill { display:inline-block; padding:5px 10px; border-radius:999px; background:#eeedff; color:#5c50cf; font-size:.73rem; font-weight:800; margin-bottom:12px; }
.sg-note { background:#eef7ff; border:1px solid #dcecff; color:#385a7b; border-radius:13px; padding:13px 16px; font-size:.88rem; }
.sg-footer { color:#8b94a8; font-size:.78rem; text-align:center; padding:22px 0 4px; }
@media (max-width: 700px) { .sg-hero { padding:24px 22px; } .sg-hero h1 { font-size:1.7rem; } }
</style>
""", unsafe_allow_html=True)


def hero(eyebrow, title, description):
    st.markdown(
        f'<div class="sg-hero"><div class="sg-eyebrow">{eyebrow}</div>'
        f'<h1>{title}</h1><p>{description}</p></div>',
        unsafe_allow_html=True,
    )


def section_label(label):
    st.markdown(f'<div class="sg-section">{label}</div>', unsafe_allow_html=True)


st.sidebar.markdown("""
<div style="padding:12px 8px 20px 8px">
  <div style="font-size:2rem">🎯</div>
  <div style="font-family:Space Grotesk,sans-serif;font-size:1.45rem;font-weight:700;line-height:1.1">SkillGap AI</div>
  <div style="color:#b9bddc;font-size:.82rem;margin-top:7px">Your DSA learning companion</div>
</div>
""", unsafe_allow_html=True)
menu = st.sidebar.radio(
    "WORKSPACE",
    ["🏠 Dashboard", "📝 Assessments", "💻 Code Practice", "📊 My Progress", "✨ Recommendations", "🗺️ Learning Roadmap"],
    label_visibility="visible",
)
menu = menu.split(" ", 1)[1]
st.sidebar.divider()
st.sidebar.caption("BUILD • PRACTISE • IMPROVE")
if PUBLIC_MODE:
    st.sidebar.info("Public demo · Your activity is kept only for this browser session.")
else:
    st.sidebar.caption("Local mode · Progress is saved in your SQLite database.")

if PUBLIC_MODE:
    st.markdown('<div class="sg-note">🌐 <b>Live demo mode:</b> assessment and progress data stay within your current browser session. C++ execution is disabled online to protect the public server.</div>', unsafe_allow_html=True)

if menu == "Dashboard":
    assessments, submissions = get_results(), get_code_results()
    total_questions = sum(row[3] or 0 for row in assessments)
    correct_answers = sum(row[2] or 0 for row in assessments)
    accuracy = correct_answers / total_questions * 100 if total_questions else 0
    topics_assessed = len({row[1] for row in assessments})
    unique_solved = len({row[1] for row in submissions if row[2] == "Passed"})

    hero("PERSONAL DSA WORKSPACE", "Find your gaps. Build your strengths.",
         "A focused learning companion that turns your DSA practice history into clear next steps, concept recommendations and a roadmap you can follow.")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Correct answers", correct_answers, help="Total correct answers across your assessments.")
    c2.metric("Assessment accuracy", f"{accuracy:.1f}%")
    c3.metric("Topics explored", topics_assessed)
    c4.metric("Problems solved", unique_solved)

    section_label("YOUR LEARNING OVERVIEW")
    left, right = st.columns([1.25, 1])
    with left:
        with st.container(border=True):
            st.subheader("📈 Assessment momentum")
            if total_questions:
                st.progress(min(accuracy / 100, 1.0), text=f"Overall accuracy · {accuracy:.1f}%")
                st.caption(f"{correct_answers} correct answers out of {total_questions} questions attempted.")
            else:
                st.info("Your learning analytics will appear here after your first assessment.")
            st.metric("Coding attempts", len(submissions))
    with right:
        with st.container(border=True):
            st.subheader("🧭 Your next move")
            st.write("Build a stronger foundation by identifying the concepts that need another round of practice.")
            st.markdown("- Take a quick concept assessment\n- Practise a curated C++ problem\n- Review your learning recommendations")
    section_label("EXPLORE SKILLGAP AI")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="sg-card"><span class="sg-pill">01 · ASSESS</span><h3>📝 Check your concepts</h3><p>Test your understanding of Arrays and Recursion with short assessments.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="sg-card"><span class="sg-pill">02 · PRACTISE</span><h3>💻 Solve DSA problems</h3><p>Work through a small curated library of C++ coding challenges.</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="sg-card"><span class="sg-pill">03 · IMPROVE</span><h3>✨ Follow your roadmap</h3><p>Use repeated mistake patterns to decide what concept to revisit next.</p></div>', unsafe_allow_html=True)
    st.caption("Concept-gap detection is heuristic guidance based on recorded patterns, not a definitive diagnosis of the cause of every mistake.")

elif menu == "Assessments":
    hero("KNOWLEDGE CHECK", "Test your DSA foundations.", "Take a short assessment, review your answers and use the result to guide your next practice session.")
    show_assessment()

elif menu == "Code Practice":
    hero("HANDS-ON PRACTICE", "Turn concepts into code.", "Choose a curated problem, study its examples and write a C++ solution. Local mode supports automatic test execution.")
    if not problems:
        st.error("No problems are available in the problem library.")
    else:
        problem_name = st.selectbox("Choose a challenge", list(problems))
        problem = problems[problem_name]
        a, b, c = st.columns(3)
        a.metric("Topic", problem["topic"])
        b.metric("Difficulty", problem["difficulty"])
        c.metric("Test cases", len(problem["test_cases"]))
        with st.container(border=True):
            st.subheader(problem_name)
            st.write(problem["description"])
            st.markdown("**Concepts tested:** " + " · ".join(problem["concepts"]))
            x, y = st.columns(2)
            with x:
                st.markdown("**Example input**")
                st.code(problem["example_input"], language="text")
            with y:
                st.markdown("**Expected output**")
                st.code(problem["example_output"], language="text")
        source_code = st.text_area("Your C++ solution", value=problem["starter_code"], height=330, key=f"code_{problem_name}")
        if PUBLIC_MODE:
            st.info("Online code execution is disabled in this public demo. You can still explore the problems and copy the starter code. Run submissions in your local installation.")
            st.button("▶ Run test cases", disabled=True, width="stretch")
        elif st.button("▶ Run & submit solution", width="stretch", key="submit_code"):
            with st.spinner("Compiling and checking your solution..."):
                evaluation = evaluate_cpp(source_code, problem["test_cases"])
            results = evaluation.get("results", [])
            if evaluation.get("status") != "Compiled Successfully":
                status = evaluation.get("status", "Evaluation Error")
                message = evaluation.get("message", "The evaluator could not run the submission.")
                save_code_result(problem_name, status, 0, len(problem["test_cases"]), status, problem["concepts"])
                st.error(status)
                st.code(message)
            elif not results:
                st.warning("No test cases were returned by the evaluator.")
            else:
                passed = sum(result.get("status") == "Passed" for result in results)
                total = len(results)
                overall_status = "Passed" if passed == total else "Failed"
                first_error = next((r.get("status") for r in results if r.get("status") != "Passed"), None)
                save_code_result(problem_name, overall_status, passed, total, first_error, problem["concepts"])
                st.divider()
                st.subheader("Submission report")
                x, y = st.columns(2)
                x.metric("Test cases passed", f"{passed}/{total}")
                y.metric("Submission status", overall_status)
                if overall_status == "Passed":
                    st.success("🎉 All test cases passed. Great work!")
                else:
                    st.error(f"Some test cases failed. First failure: {first_error}")
                for index, result in enumerate(results, start=1):
                    with st.expander(f"Test case {index} · {result.get('status', 'Unknown')}"):
                        st.write("**Your output**")
                        st.code(result.get("actual_output", ""))
                        st.write("**Expected output**")
                        st.code(result.get("expected_output", ""))
                        if result.get("error"):
                            st.write("**Error details**")
                            st.code(result["error"])

elif menu == "My Progress":
    hero("PERFORMANCE INSIGHTS", "Your progress, made visible.", "Review your assessment history, coding attempts and the concepts that appear most often in your mistakes.")
    assessment_results, code_results = get_results(), get_code_results()
    if not assessment_results and not code_results:
        st.info("Your progress dashboard is ready. Complete an assessment or practise a problem to see your analytics.")
    else:
        assessment_df = None
        if assessment_results:
            assessment_df = pd.DataFrame(assessment_results, columns=["ID", "Topic", "Score", "Total Questions", "Accuracy", "Weak Concepts", "Attempted At"])
            x, y, z = st.columns(3)
            x.metric("Assessments", len(assessment_df))
            y.metric("Questions attempted", int(assessment_df["Total Questions"].sum()))
            z.metric("Average accuracy", f"{assessment_df['Accuracy'].mean():.1f}%")
            st.subheader("Assessment performance by topic")
            st.bar_chart(assessment_df.groupby("Topic")["Accuracy"].mean())
            st.subheader("Assessment history")
            st.dataframe(assessment_df.drop(columns=["ID"]), width="stretch", hide_index=True)
        if code_results:
            code_df = pd.DataFrame(code_results, columns=["ID", "Problem", "Status", "Passed Tests", "Total Tests", "Error Category", "Submitted At", "Problem Concepts"])
            st.divider()
            st.subheader("Coding performance")
            x, y, z = st.columns(3)
            x.metric("Submissions", len(code_df))
            y.metric("Passed", int((code_df["Status"] == "Passed").sum()))
            z.metric("Not passed", int((code_df["Status"] != "Passed").sum()))
            st.dataframe(code_df.drop(columns=["ID"]), width="stretch", hide_index=True)
        st.divider()
        st.subheader("Concept signals")
        possible_gaps, observed_errors, _ = analyze_gaps()
        all_gaps = {**observed_errors, **possible_gaps}
        if all_gaps:
            weakness_df = pd.DataFrame(sorted(all_gaps.items(), key=lambda item: item[1], reverse=True), columns=["Concept", "Recorded signals"])
            st.caption("Counts show concepts associated with incorrect assessment answers or failed coding problems. They do not prove the exact cause of a coding failure.")
            st.bar_chart(weakness_df.set_index("Concept"))
        else:
            st.success("No concept-related mistakes recorded yet. Keep practising!")

elif menu == "Recommendations":
    hero("PERSONALIZED NEXT STEPS", "Know what to work on next.", "Recommendations are based on repeated concept patterns in your assessment and coding history.")
    recommendations, observed_errors, stats = get_recommendations()
    a, b, c, d = st.columns(4)
    a.metric("Coding attempts", stats["total_submissions"])
    b.metric("Passed", stats["passed"])
    c.metric("Failed", stats["failed"])
    d.metric("Compile errors", stats["compilation_errors"])
    if recommendations:
        st.subheader("Priority learning recommendations")
        for item in recommendations:
            with st.expander(f"{item['topic']}  ·  {item['priority']} priority"):
                st.write(f"**Concept:** {item['concept']}")
                st.write(f"**Repeated signals:** {item['mistakes']}")
                st.write(f"**Learn:** {item['advice']}")
                st.write(f"**Practise:** {item['practice']}")
    else:
        st.success("No repeated mistake patterns detected yet. Complete more assessments and practice problems to build a useful learning history.")
    if observed_errors:
        st.subheader("Keep an eye on these concepts")
        for concept, count in observed_errors.items():
            st.info(f"{concept} · {count} recorded signal(s). More practice data is needed.")

elif menu == "Learning Roadmap":
    hero("YOUR STUDY PLAN", "A clearer path to improvement.", "Use this suggested sequence to revisit concepts associated with repeated mistakes and keep building your DSA foundation.")
    recommendations, observed_errors, _ = get_recommendations()
    roadmap = generate_roadmap(recommendations, observed_errors)
    if roadmap:
        for index, item in enumerate(roadmap, start=1):
            with st.expander(f"Step {index} · {item['topic']} · {item['priority']} priority"):
                st.write(f"**Concept:** {item['concept']}")
                st.write(f"**Recorded signals:** {item['mistakes']}")
                st.write(f"**What to learn:** {item['advice']}")
                st.write(f"**Practice task:** {item['practice']}")
                st.caption(f"Suggested status: {item['status']}")
    else:
        st.success("Your roadmap will appear after you complete assessments and coding practice.")

st.markdown('<div class="sg-footer">SkillGap AI · Learn deliberately. Practise consistently. Improve continuously.</div>', unsafe_allow_html=True)
