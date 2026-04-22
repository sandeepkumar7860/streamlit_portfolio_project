import streamlit as st

st.set_page_config(page_title="Sandeep Kumar | Portfolio", layout="wide")

# ---------- HEADER ----------
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .header {
        text-align: center;
        padding: 20px;
    }
    .section {
        padding: 20px;
        background-color: white;
        border-radius: 15px;
        margin-bottom: 20px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<div class='header'>", unsafe_allow_html=True)
st.title("Sandeep Kumar")
st.subheader("B.Tech Student | Aspiring Software Developer")
st.write("📍 India | 📧 9512sandy@gmail.com | 📱 +91-8002355251")
st.markdown("</div>", unsafe_allow_html=True)

# ---------- ABOUT ----------
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.header("👨‍💻 About Me")
st.write("""
I am a passionate B.Tech 3rd year student with strong interest in 
Data Structures & Algorithms, Web Development, Machine Learning, 
Deep Learning and Data Analytics.

I love solving coding problems and building real-world projects.
""")
st.markdown("</div>", unsafe_allow_html=True)

# ---------- EDUCATION ----------
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.header("🎓 Education")
st.write("**B.Tech in Information Technology**")
st.write("JSS Academy of Technical Education")
st.write("2023 - 2027")
st.write("CGPA: 9.0 ")
st.markdown("</div>", unsafe_allow_html=True)

# ---------- SKILLS ----------
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.header("🛠 Technical Skills")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Programming")
    st.write("- Python")
    st.write("- C++")
    st.write("- SQL")

with col2:
    st.subheader("Technologies")
    st.write("- Django")
    st.write("- Machine Learning")
    st.write("- Deep Learning")
    st.write("- Data Analytics")

st.markdown("</div>", unsafe_allow_html=True)

# ---------- PROJECTS ----------
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.header("🚀 Projects")

st.subheader("1️⃣ Student Management System")
st.write("Built using Django & SQLite for managing student data.")

st.subheader("2️⃣ ML Prediction Model")
st.write("Built a Machine Learning model using Scikit-learn for prediction tasks.")

st.subheader("3️⃣ Data Analytics Dashboard")
st.write("Created data visualization dashboard using Python and Pandas.")

st.markdown("</div>", unsafe_allow_html=True)

# ---------- ACHIEVEMENTS ----------
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.header("🏆 Achievements")
st.write("- Solved 300+ DSA problems")
st.write("- Active on LeetCode & Coding Platforms")
st.write("- Participated in Hackathons")
st.markdown("</div>", unsafe_allow_html=True)

# ---------- CONTACT ----------
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.header("📬 Contact Me")
st.write("Leetcode: https://leetcode.com/u/sandy9512/")
st.write("Linkdin: https://www.linkedin.com/in/sandeep-yadav-2b9634328")
st.write("Portfolio: Coming Soon...")
st.markdown("</div>", unsafe_allow_html=True)

st.success("Thank you for visiting my portfolio 🙌")
