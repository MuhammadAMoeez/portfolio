import streamlit as st
import pandas as pd

st.sidebar.title(":red[Navigation]")
section = st.sidebar.radio("Go To", ['About', 'Skills', 'Education', 'Experience', 'Contact' ])


skills = {

    'python' : 0.8,
    'Streamlit' : 0.9,
    'N8N' : 0.8,
    'SQL' : 0.7

}

st.title("Muhammad :red[A. Moeez]")
#st.subheader("AI Engineer | Full Stack Python Developer")


if section == "About":
    st.header("🚀 About Me")
   
    st.write(
        
        f"""I am a dedicated **AI Engineer** and Full Stack **Python Developer** passionate about building intelligent systems that solve real-world problems.
         With a strong foundation in Python and data-driven technologies, I specialize in creating seamless, end-to-end applications—from backend logic and AI integration to interactive front-end interfaces.

   What I Do:

  1. AI Development: Designing and implementing machine learning models and AI-driven workflows (like N8N).

  2. Full Stack Python: Building robust web applications using frameworks like Streamlit and FastAPI.

  3. Data Engineering: Managing and optimizing data using SQL and Pandas to ensure high-performance applications.

  4. Problem Solving: Translating complex business requirements into scalable technical solutions.

My goal is to leverage the power of Artificial Intelligence to create tools that are not only powerful but also intuitive and accessible."""
             
             
             )

elif section ==   'Skills' :
    st.header("Skills Overview 🧠")
    for skills, level in skills.items():
        st.write(skills)
        st.progress(level)
   ## df_skills = pd.DataFrame(
      ##  {
        ##    "Skills" : list(skills.keys()),
          ##  "proficiency" : list(skills.values())
        #}
    
    #)
   # st.bar_chart(df_skills.set_index("Skill"))


elif section ==   'Experience' :
 st.header("Work Experience")
 
 with st.expander("Data Scientist | ZavGenX | Feb 2024" ):
    st.write(f"""
        - Create AI Automation with the help of Make.com
        - Create several website with wordpress
        - Work with pandas and little bit streamlit

          
""")
 
 with st.expander("AI Engineer| Upwork | Aug 2024" ):
    st.write(f"""
        - Work with N8N and Create AI Automations
        - Create AI Chatbot and AI agents with n8n and streamlit
        - Create AI Tools and Applications with streamlit and pandas

""")
 

elif section ==   'Education' :
    st.write("Intermediate in Computer Sciences From :blue[2023 - 2025] :red[Kips]")
    st.write("BS in DataScience :blue[2025 - continue] :red[FAST]")
    

elif section == 'Contact':
    st.header("Contact Me 📞")
    col1, col2 = st.columns(2)

    # All lines below must be indented (pushed to the right)
    with col1:
        st.text_input("Enter Your Name")
        st.text_input("Enter Your Email")
    
    with col2:
        st.text_input("Enter your Number ☎️")
        st.text_input("Enter your Country")

    message = st.text_area("Message")

    if st.button("send me"):
        st.success("I received your message, I will respond back!!")