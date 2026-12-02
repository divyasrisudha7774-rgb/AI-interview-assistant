import streamlit as st
from groq import Groq
st.set_page_config(page_title = "ai_interview_assitant")
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by DIVYA")
role = st.selectbox("job role",
 ["python developer","java developer","data analyst","full stack developer"])
key=st.secrets("groq_api_key")
client = Groq(api_key=key)
prompt = "generate 5 interview questions for the role of "+ role
if st.button("Generate response"):
  response = client.chat.completions.creates(
   
   model = "openai-gpt-oss-120b",
   messages = [{"role":"system","content":"you are a 10 years experienced technical interviewer"}.
                {"role":"user","content":prompt}],
                temperature = 0.7)
                
  output = response.choices[0].messages.content
  st.write(output)
                    
