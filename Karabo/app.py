
import streamlit as st

# ==========================================
# KARABO MATHEBULA - PERSONAL PORTFOLIO
# ==========================================

st.set_page_config(
    page_title="Karabo Mathebula | Portfolio",
    page_icon="KARABO M",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PERSONAL INFORMATION
# ==========================================

NAME = "Karabo Mathebula"
LOCATION = "South Africa"
EMAIL = "Kmathebula748@gmail.com"
PHONE = '0769008162'

BIO = """
I am a Computer Information Systems graduate from the
University of the Free State, with a passion for technology,
data analysis and solving business problems.

I am particularly interested in using data and technology
to support informed business decisions, improve processes
and develop practical solutions.

I am currently looking forward to starting my professional
career in a junior Business Analyst role or a related
data-focused position.
"""

EDUCATION = [
    {
        "institution": "University of the Free State",
        "qualification": "Bachelor's Degree in Computer Information Systems",
        "status": "Completed"
    }
]

SKILLS = {
    "Programming": ["Python", "C#", "HTML", "CSS"],
    "Data & Database": ["SQL", "Microsoft Excel (Advanced)"],
    "Business Intelligence": ["Power BI"]
}

INTERESTS = [
    "Technology",
    "Programming",
    "Data Analysis",
    "Chess",
    "Anime"
]

ACHIEVEMENTS = [
    {
        "title": "Bachelor's Degree in Computer Information Systems",
        "description": "Completed studies at the University of the Free State."
    },
    {
        "title": "Community Service Learning",
        "description": "Participated in the Community Service Learning programme at UFS."
    }
]

CAREER_GOALS = [
    "Begin my professional journey in a Junior Business Analyst role.",
    "Develop practical experience in business analysis and data analytics.",
    "Strengthen my technical and professional skills.",
    "Establish my own computer and technology business in the future."
]

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F7F7F5;
    color: #202020;
}

[data-testid="stSidebar"] {
    background-color: #171717;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.main-title {
    font-size: 48px;
    font-weight: 700;
    color: #171717;
    letter-spacing: -2px;
}

.subtitle {
    font-size: 19px;
    color: #777777;
}

.section-title {
    font-size: 27px;
    font-weight: 650;
    color: #202020;
    border-bottom: 1px solid #DDDDDD;
    padding-bottom: 10px;
}

.profile-card {
    background-color: #FFFFFF;
    border: 1px solid #E5E5E5;
    padding: 24px;
    border-radius: 12px;
    margin-bottom: 15px;
}

.metric-card {
    background-color: #FFFFFF;
    padding: 20px;
    border-radius: 10px;
    border: 1px solid #E5E5E5;
    text-align: center;
}

.metric-number {
    font-size: 28px;
    font-weight: bold;
    color: #171717;
}

.metric-label {
    font-size: 13px;
    color: #777777;
}

.skill-tag {
    display: inline-block;
    background-color: #EAEAEA;
    color: #222222;
    padding: 8px 14px;
    border-radius: 5px;
    margin: 4px;
    font-size: 13px;
}

.footer {
    text-align: center;
    color: #888888;
    padding: 30px;
    font-size: 12px;
}

a {
    color: #333333;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:
    st.markdown("# KM.")
    st.caption("PERSONAL PORTFOLIO")
    st.divider()

    st.write("NAVIGATION")

    page = st.radio(
        "Select a page",
        [
            "Home",
            "About Me",
            "Education",
            "Skills",
            "Interests",
            "Achievements",
            "Career Goals",
            "Contact"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("PROFESSIONAL PROFILE")
    st.write(NAME)
    st.write(LOCATION)

    st.divider()
    st.caption("Designed with Python & Streamlit")

# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.markdown(
        '<p class="subtitle">COMPUTER INFORMATION SYSTEMS GRADUATE</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-title">Karabo<br>Mathebula.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Aspiring Business Analyst | Data Analyst</p>',
        unsafe_allow_html=True
    )

    st.write(
        "Turning information into insights and ideas into solutions."
    )

    st.write("📍 South Africa")

    st.divider()

    st.markdown(
        '<div class="section-title">Welcome to my portfolio</div>',
        unsafe_allow_html=True
    )

    st.write(BIO)

    st.write("### Professional Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-number">01</div>
            <div class="metric-label">CIS Graduate</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-number">07</div>
            <div class="metric-label">Listed Technical Skills</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-number">02</div>
            <div class="metric-label">Listed Achievements</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.info(
        "My goal is to combine technology, analytical thinking "
        "and business knowledge to create meaningful solutions."
    )

# ==========================================
# ABOUT ME
# ==========================================

elif page == "About Me":

    st.title("About Me")
    st.caption("GET TO KNOW ME")

    st.markdown("### Who I Am")

    st.write(BIO)

    st.markdown("### My Professional Identity")

    st.write("""
    My background in Computer Information Systems has
    introduced me to the relationship between information
    technology and business operations.

    I am interested in understanding business challenges,
    analysing information and identifying opportunities
    where technology can improve decision-making.
    """)

    st.markdown("### Personal Interests")

    st.write(
        "Outside my professional interests, I enjoy playing "
        "chess and watching anime. Chess helps me exercise "
        "strategic thinking, patience and problem-solving."
    )

# ==========================================
# EDUCATION
# ==========================================

elif page == "Education":

    st.title("Education")
    st.caption("MY ACADEMIC BACKGROUND")

    for item in EDUCATION:

        with st.container(border=True):
            st.subheader(item["qualification"])
            st.write(item["institution"])
            st.success(item["status"])

    st.markdown("### Academic Focus")

    st.write("""
    Computer Information Systems combines business
    understanding with information technology.

    My academic background provides a foundation for
    pursuing opportunities in business analysis,
    data analysis and technology.
    """)

# ==========================================
# SKILLS
# ==========================================

elif page == "Skills":

    st.title("Technical Skills")
    st.caption("TOOLS AND TECHNOLOGIES")

    for category, skills in SKILLS.items():

        st.subheader(category)

        for skill in skills:
            st.markdown(
                f'<span class="skill-tag">{skill}</span>',
                unsafe_allow_html=True
            )

    st.divider()

    st.markdown("### Areas of Professional Interest")

    st.write("""
    - Data analysis and interpretation
    - Business process understanding
    - Database management
    - Business intelligence
    - Software development
    """)

# ==========================================
# INTERESTS
# ==========================================

elif page == "Interests":

    st.title("Interests & Hobbies")
    st.caption("WHAT I ENJOY")

    interest_descriptions = {
        "Technology": "Exploring technology and how it can solve real-world problems.",
        "Programming": "Learning how to develop software and practical applications.",
        "Data Analysis": "Discovering patterns and insights through data.",
        "Chess": "Developing strategic thinking, patience and problem-solving.",
        "Anime": "Enjoying Japanese animation, storytelling and creativity."
    }

    for interest, description in interest_descriptions.items():

        with st.container(border=True):
            st.subheader(interest)
            st.write(description)

# ==========================================
# ACHIEVEMENTS
# ==========================================

elif page == "Achievements":

    st.title("Achievements")
    st.caption("ACADEMIC AND PERSONAL MILESTONES")

    for achievement in ACHIEVEMENTS:

        with st.container(border=True):
            st.subheader(achievement["title"])
            st.write(achievement["description"])

# ==========================================
# CAREER GOALS
# ==========================================

elif page == "Career Goals":

    st.title("Career Goals")
    st.caption("MY PROFESSIONAL JOURNEY")

    st.markdown("### My Vision")

    st.write("""
    My ambition is to establish myself in the technology
    and business environment, grow professionally and
    eventually build my own computer business.
    """)

    st.markdown("### My Career Roadmap")

    for number, goal in enumerate(CAREER_GOALS, start=1):

        with st.container(border=True):
            st.markdown(f"**STEP {number:02d}**")
            st.write(goal)

# ==========================================
# CONTACT
# ==========================================

elif page == "Contact":

    st.title("Contact Me")
    st.caption("LET'S CONNECT")

    st.write("""
    I am open to professional opportunities, networking
    and conversations relating to business analysis,
    data analytics and technology.
    """)

st.markdown("### Contact Information")

st.write(f"**Name:** {NAME}")
st.write(f"**Location:** {LOCATION}")
st.write(f"**Email:** {EMAIL}")

st.markdown(
    f"**Number:** <a href='tel:{PHONE}'>{PHONE}</a>",
    unsafe_allow_html=True
)

st.link_button(
    "Send me an email",
    f"mailto:{EMAIL}",
    use_container_width=True
)

st.divider()

st.write("I look forward to connecting with you.")

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    '<div class="footer">'
    '© 2026 Karabo Mathebula | Personal Portfolio<br>'
    'Built with Python and Streamlit'
    '</div>',
    unsafe_allow_html=True
)
