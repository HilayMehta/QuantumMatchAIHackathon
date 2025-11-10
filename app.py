# import streamlit as st
# import requests
# import pandas as pd

# st.set_page_config(page_title="WARREN-C™ Skills Score", layout="wide")

# st.title("⚙️ QuantumMatch AI Hackathon")
# st.markdown("This demo ranks candidates based on **Skills × Required Weights** using the WARREN-C™ methodology.")

# # -------------------------
# # Job description input
# # -------------------------
# st.header("🧠 Job Description Skills")
# role = st.text_input("Role", "Machine Learning Engineer")

# skills_data = {
#     "Python": 0.9,
#     "TensorFlow": 0.8,
#     "SQL": 0.6,
#     "AWS": 0.8,
#     "Docker": 0.7,
#     "RAG": 0.7
# }

# cols = st.columns(len(skills_data))
# required_skills = {}
# for i, (skill, val) in enumerate(skills_data.items()):
#     required_skills[skill] = cols[i].number_input(
#         f"{skill}", min_value=0.0, max_value=1.0, value=float(val), step=0.1
#     )

# # -------------------------
# # Candidate skill input
# # -------------------------
# st.header("👥 Candidate Skill Ratings (0–1 scale)")

# default_candidates = {
#     "Alice Chen": {
#         "Python": 1.0,
#         "TensorFlow": 1.0,
#         "SQL": 1.0,
#         "AWS": 1.0,
#         "Communication": 1.0,
#         "PyTorch": 1.0,
#         "Docker": 1.0,
#         "RAG": 1.0
#     },
#     "Rahul Sharma": {
#         "Python": 1.0,
#         "AWS": 1.0,
#         "Data Engineering": 1.0,
#         "SQL": 1.0,
#         "Spark": 1.0,
#         "Kubernetes": 1.0,
#         "Java": 1.0
#     },
#     "Sofia Alvarez": {
#         "Python": 1.0,
#         "TensorFlow": 1.0,
#         "NLP": 1.0,
#         "PyTorch": 1.0,
#         "Deep Learning": 1.0,
#         "Computer Vision": 1.0,
        
#     },
#     "Michael Lee": {
#         "Python": 1.0,
#         "C++": 1.0,
#         "AWS": 1.0,
#         "SQL": 1.0,
#         "MLOps": 1.0,
#         "Docker": 1.0,
#         "CI/CD": 1.0
#     },
#     "Priya Patel": {
#         "Python": 1.0,
#         "Data Analysis": 1.0,
#         "Power BI": 1.0,
#         "Machine Learning": 1.0,
#         "Statistics": 1.0,
#         "Communication": 1.0,
#         "Excel": 1.0
#     }
# }

# candidates = []
# for name, skills in default_candidates.items():
#     with st.expander(f"🍀 {name}"):
#         cand_skills = {}
#         cols = st.columns(len(skills))
#         for i, (skill, val) in enumerate(skills.items()):
#             cand_skills[skill] = cols[i].number_input(
#                 f"{skill} ({name})",
#                 min_value=0.0,
#                 max_value=1.0,
#                 value=float(val),
#                 step=0.1,
#                 key=f"{name}_{skill}"
#             )
#         candidates.append({"name": name, "skills": cand_skills})

# # -------------------------
# # API call to backend
# # -------------------------
# if st.button("🚀 Rank Candidates"):
#     payload = {"job": {"role": role, "required_skills": required_skills}, "candidates": candidates}

#     with st.spinner("Calculating scores..."):
#         try:
#             response = requests.post("http://127.0.0.1:8000/api/v1/skills_score", json=payload)
#             if response.status_code == 200:
#                 data = response.json()
#                 st.success(f"Ranking for Role: {data['role']}")

#                 # Display bar chart
#                 df = pd.DataFrame(
#                     [{"Name": c["name"], "Skills Score": c["skills_score"]} for c in data["candidates_ranked"]]
#                 ).sort_values("Skills Score", ascending=False)

#                 st.subheader("🏆 Top Ranked Candidates")
#                 st.bar_chart(df.set_index("Name"))

#                 # Detailed breakdown
#                 for c in data["candidates_ranked"]:
#                     st.markdown(f"### 🧩 {c['name']} — **Score: {c['skills_score']}**")
#                     breakdown_df = pd.DataFrame(c["breakdown"])
#                     st.dataframe(
#                         breakdown_df[["skill", "candidate_level", "required_weight", "contribution", "explanation"]],
#                         use_container_width=True
#                     )

#                 st.caption(data["explainability"])
#             else:
#                 st.error(f"❌ Error: {response.text}")
#         except Exception as e:
#             st.error(f"⚠️ Failed to connect to API: {e}")






# import streamlit as st
# import requests
# import pandas as pd
# import time

# st.set_page_config(page_title="WARREN-C™ Skills Score", layout="wide")

# st.title(" QuantumMatch AI Hackathon")
# st.markdown("Upload candidate resumes and model instantly analyzes each candidates skills and ranks them according to Job Description Skills")

# # -------------------------
# # Job description input
# # -------------------------
# # st.header(" Job Description Skills")
# # role = st.text_input("Role", "Machine Learning Engineer")

# st.header("Role")

# role_options = ["Machine Learning Engineer", "Data Scientist", "Software Engineer"]
# role = st.selectbox("Select Role", role_options, index=0)


# role_options = ["Machine Learning Engineer", "Data Scientist", "Software Engineer"]
# role = st.selectbox("Select Role", role_options, index=0)

# # Dummy job descriptions for each role
# job_descriptions = {
#     "Machine Learning Engineer": """
# We are looking for a Machine Learning Engineer to design, train, and deploy scalable ML models.
# The role involves experience with TensorFlow or PyTorch, data pipelines, MLOps, and cloud deployment (AWS or GCP).
# Strong Python and problem-solving skills are essential.
#     """,
#     "Data Scientist": """
# We are seeking a Data Scientist to analyze large datasets, build predictive models, and extract actionable insights.
# Experience with Python, SQL, statistics, visualization tools (Power BI/Tableau), and machine learning algorithms is required.
# Knowledge of NLP or experimentation is a plus.
#     """,
#     "Software Engineer": """
# We are hiring a Software Engineer to design and build reliable, maintainable, and scalable applications.
# Proficiency in Python or Java, understanding of data structures, algorithms, and experience with system design or cloud deployment is expected.
#     """
# }


# skills_data = {
#     "Python": 0.9,
#     "TensorFlow": 0.8,
#     "SQL": 0.6,
#     "AWS": 0.8,
#     "Docker": 0.7,
#     "RAG": 0.7
# }

# cols = st.columns(len(skills_data))
# required_skills = {}
# for i, (skill, val) in enumerate(skills_data.items()):
#     required_skills[skill] = cols[i].number_input(
#         f"{skill}", min_value=0.0, max_value=1.0, value=float(val), step=0.1
#     )

# # -------------------------
# # Simulated Resume Upload Section
# # -------------------------
# st.header(" Upload Candidate Resumes")
# uploaded_files = st.file_uploader(
#     "Upload up to 5 resumes (PDF format)", type=["pdf"], accept_multiple_files=True
# )

# if uploaded_files:
#     st.info(f"{len(uploaded_files)} resume(s) uploaded successfully. Parsing and analyzing skills...")

#     # Simulated progress bar (for demo effect)
#     progress = st.progress(0)
#     status_text = st.empty()
#     for i in range(100):
#         time.sleep(0.02)
#         progress.progress(i + 1)
#         status_text.text(f"Analyzing resume text... {i + 1}%")
#     time.sleep(0.5)
#     progress.empty()
#     status_text.text(" Resume parsing completed!")

# # -------------------------
# # Hardcoded Candidate Data (Simulated from PDFs)
# # -------------------------
# default_candidates = {
#     "Alice Chen": {
#         "Python": 1.0,
#         "TensorFlow": 1.0,
#         "SQL": 1.0,
#         "AWS": 1.0,
#         "Communication": 1.0,
#         "PyTorch": 1.0,
#         "Docker": 1.0,
#         "RAG": 1.0
#     },
#     "Rahul Sharma": {
#         "Python": 1.0,
#         "AWS": 1.0,
#         "Data Engineering": 1.0,
#         "SQL": 1.0,
#         "Spark": 1.0,
#         "Kubernetes": 1.0,
#         "Java": 1.0
#     },
#     "Sofia Alvarez": {
#         "Python": 1.0,
#         "TensorFlow": 1.0,
#         "NLP": 1.0,
#         "PyTorch": 1.0,
#         "Deep Learning": 1.0,
#         "Computer Vision": 1.0,
#         "RAG": 1.0
#     },
#     "Michael Lee": {
#         "Python": 1.0,
#         "C++": 1.0,
#         "AWS": 1.0,
#         "SQL": 1.0,
#         "MLOps": 1.0,
#         "Docker": 1.0,
#         "CI/CD": 1.0
#     },
#     "Priya Patel": {
#         "Python": 1.0,
#         "Data Analysis": 1.0,
#         "Power BI": 1.0,
#         "Machine Learning": 1.0,
#         "Statistics": 1.0,
#         "Communication": 1.0,
#         "Excel": 1.0
#     }
# }

# candidates = [{"name": name, "skills": skills} for name, skills in default_candidates.items()]

# # -------------------------
# # Trigger WARREN-C™ API
# # -------------------------
# if st.button("🚀 Generate Rankings"):
#     payload = {"job": {"role": role, "required_skills": required_skills}, "candidates": candidates}

#     with st.spinner("Computing candidates scores..."):
#         try:
#             response = requests.post("http://127.0.0.1:8000/api/v1/skills_score", json=payload)
#             if response.status_code == 200:
#                 data = response.json()
#                 st.success(f"✅ Ranking complete for role: {data['role']}")

#                 # Display bar chart of ranked candidates
#                 df = pd.DataFrame(
#                     [{"Name": c["name"], "Skills Score": c["skills_score"]} for c in data["candidates_ranked"]]
#                 ).sort_values("Skills Score", ascending=False)

#                 st.subheader("🏆 Top Ranked Candidates")
#                 st.bar_chart(df.set_index("Name"))

#                 # # Detailed explainable breakdown
#                 # for c in data["candidates_ranked"]:
#                 #     st.markdown(f"### 🧩 {c['name']} — **Score: {c['skills_score']}**")
#                 #     breakdown_df = pd.DataFrame(c["breakdown"])
#                 #     st.dataframe(
#                 #         breakdown_df[["skill", "candidate_level", "required_weight", "contribution", "explanation"]],
#                 #         use_container_width=True
#                 #     )

#                 # st.caption(data["explainability"])
#             else:
#                 st.error(f"❌ API Error: {response.text}")
#         except Exception as e:
#             st.error(f"⚠️ Failed to connect to API: {e}")

# # -------------------------
# # Footer
# # -------------------------
# st.markdown("---")
# st.caption("QuantumMatch AI Hackathon 2025")

import streamlit as st
import requests
import pandas as pd
import time
import altair as alt
# -------------------------
# Page setup
# -------------------------
st.set_page_config(page_title="WARREN-C™ Skills Score", layout="wide")

st.title("⚙️ QuantumMatch AI Hackathon")
st.markdown(
    "Upload candidate resumes — the model analyzes their skills and ranks them using the **WARREN-C™ methodology**, dynamically adjusting to the selected role."
)

# -------------------------
# Role selection and job description
# -------------------------
st.header("🧠 Select a Role")

role_options = ["Machine Learning Engineer", "Data Scientist", "Software Engineer"]
role = st.selectbox("Choose Role", role_options, index=0)

job_descriptions = {
    "Machine Learning Engineer": """
We are looking for a Machine Learning Engineer to design, train, and deploy scalable ML models.
The role involves experience with TensorFlow or PyTorch, data pipelines, MLOps, and cloud deployment (AWS or GCP).
Strong Python and problem-solving skills are essential.
""",
    "Data Scientist": """
We are seeking a Data Scientist to analyze large datasets, build predictive models, and extract actionable insights.
Experience with Python, SQL, statistics, visualization tools (Power BI/Tableau), and machine learning algorithms is required.
Knowledge of NLP or experimentation is a plus.
""",
    "Software Engineer": """
We are hiring a Software Engineer to design and build reliable, maintainable, and scalable applications.
Proficiency in Python or Java, understanding of data structures, algorithms, and experience with system design or cloud deployment is expected.
"""
}

st.markdown(f"### 📄 Job Description — *{role}*")
st.info(job_descriptions[role])

# -------------------------
# Job-specific required skills (WARREN-C™ weights)
# -------------------------
required_skills_by_role = {
    "Machine Learning Engineer": {
        "Python": 0.9,
        "TensorFlow": 0.8,
        "PyTorch": 0.8,
        "SQL": 0.6,
        "AWS": 0.7,
        "MLOps": 0.8,
        "Docker": 0.6,
        "Communication": 0.5
    },
    "Data Scientist": {
        "Python": 0.9,
        "SQL": 0.8,
        "Statistics": 0.8,
        "Machine Learning": 0.9,
        "Power BI": 0.6,
        "Data Analysis": 0.9,
        "Communication": 0.7,
        "NLP": 0.6
    },
    "Software Engineer": {
        "Python": 0.8,
        "Java": 0.9,
        "C++": 0.8,
        "System Design": 0.9,
        "SQL": 0.7,
        "AWS": 0.6,
        "Docker": 0.7,
        "CI/CD": 0.8
    }
}

required_skills = required_skills_by_role[role]

# -------------------------
# Resume upload simulation
# -------------------------
st.header("📄 Upload Candidate Resumes")
uploaded_files = st.file_uploader(
    "Upload up to 5 resumes (PDF format)", type=["pdf"], accept_multiple_files=True
)

if uploaded_files:
    st.info(f"{len(uploaded_files)} resume(s) uploaded successfully. Parsing and analyzing skills...")
    progress = st.progress(0)
    status_text = st.empty()
    for i in range(100):
        time.sleep(0.015)
        progress.progress(i + 1)
        status_text.text(f"Analyzing resumes... {i + 1}%")
    time.sleep(0.5)
    progress.empty()
    status_text.text("✅ Resume parsing completed!")

# -------------------------
# Hardcoded candidate skill profiles
# -------------------------
default_candidates = {
    "Alice Chen": {
        "Python": 1.0, "TensorFlow": 1.0, "PyTorch": 1.0, "SQL": 1.0,
        "AWS": 1.0, "Docker": 1.0, "Communication": 0.9
    },
    "Rahul Sharma": {
        "Python": 0.9, "AWS": 1.0, "Data Engineering": 1.0, "SQL": 0.8,
        "Spark": 1.0, "Kubernetes": 0.9, "Java": 1.0, "Communication": 0.8
    },
    "Sofia Alvarez": {
        "Python": 1.0, "TensorFlow": 1.0, "NLP": 1.0, "PyTorch": 1.0,
        "Deep Learning": 1.0, "Computer Vision": 1.0, "Communication": 0.8
    },
    "Michael Lee": {
        "Python": 1.0, "C++": 1.0, "AWS": 1.0, "SQL": 0.9,
        "MLOps": 1.0, "Docker": 1.0, "CI/CD": 1.0, "Communication": 0.7
    },
    "Priya Patel": {
        "Python": 1.0, "Data Analysis": 1.0, "Power BI": 1.0,
        "Machine Learning": 1.0, "Statistics": 1.0, "Communication": 1.0
    }
}

candidates = [{"name": name, "skills": skills} for name, skills in default_candidates.items()]

# -------------------------
# WARREN-C™ API call
# -------------------------
if st.button("🚀 Generate WARREN-C™ Rankings"):
    payload = {"job": {"role": role, "required_skills": required_skills}, "candidates": candidates}

    with st.spinner("Computing WARREN-C™ Skill Scores..."):
        try:
            response = requests.post("http://127.0.0.1:8000/api/v1/skills_score", json=payload)
            if response.status_code == 200:
                data = response.json()
                st.success(f"✅ Ranking complete for {data['role']}")

                df = pd.DataFrame(
                    [{"Name": c["name"], "Skills Score": c["skills_score"]} for c in data["candidates_ranked"]]
                ).sort_values("Skills Score", ascending=False)

                st.subheader("🏆 Top Ranked Candidates")

# Ensure sorting by descending Skills Score
                df_sorted = df.sort_values("Skills Score", ascending=False)

                bar_chart = (
                    alt.Chart(df_sorted)
                    .mark_bar(color="#1f77b4", cornerRadiusTopLeft=5, cornerRadiusTopRight=5)  # fixed blue color
                    .encode(
                        x=alt.X("Name:N", sort="-y", title="Candidate"),
                        y=alt.Y("Skills Score:Q", title="WARREN-C™ Skill Score"),
                        tooltip=["Name", "Skills Score"]
                    )
                    .properties(width=700, height=400)
                )

                st.altair_chart(bar_chart, use_container_width=True)

                # Display scores in table
                # st.dataframe(df.reset_index(drop=True), use_container_width=True)
            else:
                st.error(f"❌ API Error: {response.text}")
        except Exception as e:
            st.error(f"⚠️ Failed to connect to API: {e}")

# -------------------------
# Footer
# -------------------------
st.markdown("---")
st.caption("Prototype: WARREN-C™ Skills Scoring System | QuantumMatch AI Hackathon 2025")
