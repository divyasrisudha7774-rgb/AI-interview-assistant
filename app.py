import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI Interview Assistant")
st.title("AI-INTERVIEW ASSISTANT")
st.caption("Created by - Divyasri S")
# 1. SIDEBAR WITH TWO EXPANDABLE TABS
with st.sidebar:

    with st.expander("My Profile"):
        st.subheader("Profile Details")
        st.write("**Name:** Divyasri S")
        st.write("**Year:** 3rd year")
        st.write("**College:** Sethu Institute of Technology")
        st.write("**Self Introduction:**")
        st.write("""My name is Divya. I am currently pursuing my third year of B.Tech in Artificial Intelligence and Data Science at Sethu Institute Of Technology.

I am interested in Artificial Intelligence, Machine Learning, and software development. I have basic knowledge of Python and experience working with machine learning projects, including CNN-based image classification.""")
     

    with st.expander("Project Description"):
        st.subheader("AI Interview Assistant")
        st.write("""
        AI Interview Assistant is an AI-based
        application that helps students prepare
        for technical interviews.

        Users can select their job role and
        difficulty level to generate interview
        questions and answers.

        **Technologies Used:**
        - Python
        - Streamlit
        - Groq API
        - Generative AI
        """)


# 2. JOB ROLE DROPDOWN
role = st.selectbox(
    "Job Role",
    [
        "Python developer",
        "Java developer",
        "Data analyst",
        "Full stack developer"
    ]
)


# 3. DIFFICULTY DROPDOWN
difficulty = st.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)


# 4. MODEL SELECTION RADIO BUTTON
models = {
    "OpenAI GPT-OSS 120B": "openai/gpt-oss-120b",
    "OpenAI GPT-OSS 20B": "openai/gpt-oss-20b",
    "Qwen 3.8 27B": "qwen/qwen3.8-27b"
}

selected_model = st.radio(
    "Select AI Model",
    list(models.keys())
)

model_id = models[selected_model]


# 5. GROQ API CONNECTION
key = st.secrets["groq_api_key"]
client = Groq(api_key=key)


# 6. PROMPT INCLUDING ROLE AND DIFFICULTY
prompt = f"""
Generate 5 technical interview questions
for the role of {role}.

Difficulty Level: {difficulty}

Provide questions and answers according
to the selected difficulty level.
"""


# GENERATE RESPONSE WITH SPINNER
if st.button("Generate Response"):

    with st.spinner("Generating interview questions..."):

        response = client.chat.completions.create(
            model=model_id,
            messages=[
                {
                    "role": "system",
                    "content": "You are a technical interviewer with 10 years of experience."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=2000
        )

        output = response.choices[0].message.content

    st.success("Response generated successfully!")
    st.subheader("Interview Questions")
    st.write(output)
                    
