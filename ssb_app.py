import streamlit as st
import time

# --- PAGE SETUP ---
st.set_page_config(
    page_title="SSB Tactical Portal | Sainik School Ambikapur",
    page_icon="✈️",
    layout="centered",
    initial_sidebar_state="expanded"
)
# --- ULTRA DEFENCE DECORATION PACK (FONTS, RADAR, TICKER & HUD CARDS) ---
st.markdown("""
    <style>
    @import url('https://googleapis.com');

    @keyframes jetFlyBy {
        0% { transform: scale(1.0) translate(0px, 0px); }
        50% { transform: scale(1.12) translate(-18px, -10px); }
        100% { transform: scale(1.0) translate(0px, 0px); }
    }

    @keyframes radarSpin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }

    @keyframes tickerScroll {
        0% { transform: translateX(100%); }
        100% { transform: translateX(-100%); }
    }

    /* Animated Full-Screen Fighter Jet Layer */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0; left: 0;
        width: 100vw; height: 100vh;
        background-image: linear-gradient(rgba(5, 14, 30, 0.28), rgba(10, 28, 60, 0.38)),
                          url("https://getwallpapers.com");
        background-size: cover;
        background-position: center;
        z-index: -1;
        animation: jetFlyBy 18s ease-in-out infinite;
    }

    .stApp { background: transparent !important; }

    /* Main Cockpit HUD Panel */
    .block-container {
        background: linear-gradient(145deg, rgba(6, 17, 36, 0.82), rgba(11, 29, 58, 0.88));
        backdrop-filter: blur(8px);
        border-radius: 16px;
        padding: 2.2rem !important;
        margin-top: 1.5rem;
        margin-bottom: 2rem;
        border: 1.5px solid rgba(56, 189, 248, 0.55);
        box-shadow: 0 0 25px rgba(56, 189, 248, 0.25), inset 0 0 20px rgba(2, 132, 199, 0.15);
    }

    /* Futuristic Cockpit Headings */
    h1 {
        font-family: 'Orbitron', sans-serif !important;
        color: #38bdf8 !important;
        text-shadow: 0px 0px 15px rgba(56, 189, 248, 0.75);
        letter-spacing: 1.5px;
    }
    h2, h3 {
        font-family: 'Orbitron', sans-serif !important;
        color: #e2e8f0 !important;
        letter-spacing: 0.8px;
    }

    /* Military Briefing Font for All Text */
    p, li, label, .stRadio label, .stTextInput label, .stNumberInput label {
        font-family: 'Rajdhani', sans-serif !important;
        color: #f8fafc !important;
        font-size: 1.15rem !important;
    }

    /* Scrolling Defence Motto Ticker */
    .ticker-wrap {
        width: 100%;
        overflow: hidden;
        background: rgba(2, 132, 199, 0.25);
        border-top: 1px solid #38bdf8;
        border-bottom: 1px solid #38bdf8;
        padding: 6px 0;
        margin-bottom: 14px;
        border-radius: 4px;
    }
    .ticker-text {
        display: inline-block;
        white-space: nowrap;
        font-family: 'Orbitron', sans-serif;
        font-size: 0.85rem;
        color: #7dd3fc;
        letter-spacing: 2px;
        animation: tickerScroll 22s linear infinite;
    }

    /* Spinning ATC Radar Widget */
    .radar-box {
        width: 110px;
        height: 110px;
        border-radius: 50%;
        border: 2px solid #38bdf8;
        background: radial-gradient(circle, rgba(56,189,248,0.18) 0%, rgba(4,16,36,0.9) 70%);
        position: relative;
        margin: 10px auto;
        overflow: hidden;
        box-shadow: 0 0 15px rgba(56, 189, 248, 0.4);
    }
    .radar-sweep {
        position: absolute;
        top: 50%; left: 50%;
        width: 50%; height: 2px;
        background: linear-gradient(90deg, #38bdf8, transparent);
        transform-origin: 0% 0%;
        animation: radarSpin 3s linear infinite;
    }

    /* IAF Squadron Buttons */
    .stButton > button {
        font-family: 'Orbitron', sans-serif !important;
        background: linear-gradient(90deg, #0284c7 0%, #38bdf8 100%);
        color: #041024;
        font-weight: 800;
        border-radius: 8px;
        border: 2px solid #f1f5f9;
        padding: 0.6rem 1.4rem;
        box-shadow: 0 4px 14px rgba(56, 189, 248, 0.4);
        transition: all 0.25s ease;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #f8fafc 0%, #e2e8f0 100%);
        color: #071326;
        transform: translateY(-2px) scale(1.03);
    }

    /* Jet-Black PPDT Scene Box */
    [data-testid="stAlert"] {
        background-color: #fef3c7 !important;
        border: 2px solid #f59e0b !important;
        border-radius: 10px !important;
    }
    [data-testid="stAlert"] p, [data-testid="stAlert"] strong {
        color: #000000 !important;
        font-weight: 700 !important;
        font-size: 1.15rem !important;
    }
    </style>

    <div class="ticker-wrap">
        <div class="ticker-text">
            ✈️ SAINIK SCHOOL AMBIKAPUR 
               _CHARAIVETI-CHARAIVETI_
        </div>
    </div>
""", unsafe_allow_html=True)

# --- CINEMATIC MOVING JET + IAF TACTICAL HUD STYLING ---
st.markdown("""
    <style>
    @keyframes jetFlyBy {
        0% { transform: scale(1.0) translate(0px, 0px); }
        50% { transform: scale(1.12) translate(-18px, -10px); }
        100% { transform: scale(1.0) translate(0px, 0px); }
    }

    @keyframes hudGlow {
        0% { box-shadow: 0 0 15px rgba(56, 189, 248, 0.25); }
        50% { box-shadow: 0 0 28px rgba(56, 189, 248, 0.55); }
        100% { box-shadow: 0 0 15px rgba(56, 189, 248, 0.25); }
    }

    /* Animated Full-Screen Fighter Jet Layer */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0; left: 0;
        width: 100vw; height: 100vh;
        background-image: linear-gradient(rgba(5, 14, 30, 0.30), rgba(10, 28, 60, 0.40)),
                          url("https://getwallpapers.com");
        background-size: cover;
        background-position: center;
        z-index: -1;
        animation: jetFlyBy 18s ease-in-out infinite;
    }

    .stApp {
        background: transparent !important;
    }

    /* Main Tactical Glass HUD Container */
    .block-container {
        background: linear-gradient(145deg, rgba(7, 19, 38, 0.80), rgba(12, 31, 61, 0.85));
        backdrop-filter: blur(8px);
        border-radius: 18px;
        padding: 2.2rem !important;
        margin-top: 1.5rem;
        margin-bottom: 2rem;
        border: 1.5px solid rgba(56, 189, 248, 0.5);
        animation: hudGlow 4s ease-in-out infinite;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #061021 0%, #0b2142 100%) !important;
        border-right: 1px solid rgba(56, 189, 248, 0.35);
    }

    /* Headings in Sky Blue & Metallic Silver */
    h1 {
        color: #38bdf8 !important;
        text-shadow: 0px 0px 14px rgba(56, 189, 248, 0.65);
        font-family: 'Trebuchet MS', sans-serif;
        letter-spacing: 0.5px;
    }
    h2, h3 {
        color: #e2e8f0 !important;
        font-family: 'Trebuchet MS', sans-serif;
    }

    /* Custom Top Banner Badge */
    .school-badge {
        background: linear-gradient(90deg, rgba(2,132,199,0.25), rgba(56,189,248,0.15));
        border-left: 4px solid #38bdf8;
        padding: 10px 16px;
        border-radius: 6px;
        margin-bottom: 12px;
        color: #e0f2fe;
        font-weight: 600;
    }

    /* Question Cards */
    .q-card {
        background: rgba(15, 38, 72, 0.65);
        border: 1px solid rgba(148, 163, 184, 0.25);
        border-radius: 10px;
        padding: 14px 18px;
        margin-bottom: 14px;
    }

    /* IAF Squadron Buttons */
    .stButton > button {
        background: linear-gradient(90deg, #0284c7 0%, #38bdf8 100%);
        color: #041024;
        font-weight: 800;
        border-radius: 8px;
        border: 2px solid #f1f5f9;
        padding: 0.6rem 1.4rem;
        box-shadow: 0 4px 14px rgba(56, 189, 248, 0.35);
        transition: all 0.25s ease;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #f8fafc 0%, #e2e8f0 100%);
        color: #071326;
        border-color: #38bdf8;
        transform: translateY(-2px) scale(1.02);
    }

    /* Input Boxes */
    .stTextInput > div > div > input, .stNumberInput > div > div > input {
        background-color: rgba(10, 28, 56, 0.9) !important;
        color: #ffffff !important;
        border: 1px solid #38bdf8 !important;
        border-radius: 6px;
    }

    /* Crisp White Text Visibility */
    .stRadio label, .stTextInput label, .stNumberInput label, .stSelectbox label, p, li {
        color: #f8fafc !important;
        font-size: 1.04rem;
    }

    /* PPDT Flash Scene & Info Box: Bright Gold/Cream with Bold Jet-Black Text */
    [data-testid="stAlert"] {
        background-color: #fef3c7 !important;
        border: 2px solid #f59e0b !important;
        border-radius: 10px !important;
    }
    [data-testid="stAlert"] p, [data-testid="stAlert"] strong, [data-testid="stAlert"] li {
        color: #000000 !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- INITIALIZE SESSION STATE ---
if "stage" not in st.session_state:
    st.session_state.stage = "welcome"
if "score" not in st.session_state:
    st.session_state.score = 0
if "name" not in st.session_state:
    st.session_state.name = "Cadet"
if "house" not in st.session_state:
    st.session_state.house = "Manekshaw House"

# --- SIDEBAR: CADET DOSSIER & PROGRESS ---
with st.sidebar:
    st.markdown("## 🎖️ CADET DOSSIER")
    st.markdown(f"**Academy:** Sainik School Ambikapur")
    st.markdown(f"**Cadet:** {st.session_state.name}")
    st.markdown(f"**House:** {st.session_state.house}")
    st.divider()
    
    st.markdown("### 📡 Mission Progress")
    stage_map = {
        "welcome": ("0% — Briefing Room", 0.0),
        "oir": ("20% — Stage 1: OIR", 0.2),
        "srt": ("45% — Stage 2: SRT", 0.45),
        "ppdt": ("70% — Stage 3: PPDT", 0.70),
        "wat": ("90% — Stage 4: WAT", 0.90),
        "result": ("100% — Board Conference", 1.0)
    }
    label_txt, prog_val = stage_map[st.session_state.stage]
    st.write(label_txt)
    st.progress(prog_val)
    
    st.divider()
    st.caption("🇮🇳 *Duty, Honour, Country*")
    st.caption("✈️ *Touch the Sky with Glory*")

# --- TOP HEADER BANNER ---
st.markdown('<div class="school-badge">🇮🇳 SAINIK SCHOOL AMBIKAPUR • FUTURE OFFICERS TRAINING WING</div>', unsafe_allow_html=True)
st.title("✈️ AFSB / SSB Cadet Simulator")
st.markdown("*Interactive 5-Day Selection Board Assessment — Test your **Officer Like Qualities (OLQs)***")
st.markdown("MADE BY :- 1378 Cdt Shrujal Suryawanshi")
st.divider()
# ==========================================
# STAGE 0: WELCOME SCREEN
#      !!!Sainik school Ambikapur!!!
# ==========================================
# ==========================================
# STAGE 0: WELCOME & SSB INTRODUCTION PAGE
# ==========================================
if st.session_state.stage == "welcome":
    st.subheader(" Welcome to the Services Selection Board (SSB) Portal")
    
    st.markdown("""
    ### 📖 What is SSB?
    The **Services Selection Board (SSB)** is a **5-day personality and intelligence assessment** conducted by the Indian Armed Forces (Army, Navy, and Air Force) to select future officers for **NDA, CDS, TES, and AFCAT**. 
    
    Unlike ordinary school exams, SSB does not look for bookish rote learning—it tests your **15 Officer Like Qualities (OLQs)** across three psychological techniques (**Manasa, Vacha, Karmana** — *Thought, Speech, and Action*).
    """)

    st.divider()
    st.markdown("### 🗓️ Overview of the 5-Day SSB Journey")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        * **Day 1 (Screening Test):**
          * **OIR Test:** Verbal & Non-Verbal Reasoning.
          * **PPDT:** Picture Perception & Discussion Test (30-second observation + story writing).
        * **Day 2 (Psychology Tests):**
          * **TAT / WAT / SRT / SD:** Subconscious reactions under strict time pressure.
        """)
    with col2:
        st.markdown("""
        * **Day 3 & 4 (GTO Ground Tasks):**
          * Group Discussions, GPE, Progressive Group Tasks (PGT), Lecturette & Individual Obstacles.
        * **Day 5 (Personal Interview & Conference):**
          * One-on-one interview with the IO followed by the final Board Conference.
        """)

    st.divider()
    st.markdown("### 🎯 How This Simulator Works (Sainik School Ambikapur Edition)")
    st.info("""
    * **Stage 1 — OIR Test:** Solve logical & numerical puzzles rapidly.
    * **Stage 2 — SRT:** Pick the most practical, socially responsible officer action.
    * **Stage 3 — PPDT Challenge:** Observe each flashed scene for **4 seconds** and answer from memory.
    * **Stage 4 — WAT:** Write positive, courageous sentences showing leadership and determination.
    """)

    st.divider()
    name_input = st.text_input("Enter your Name & School Number, Cadet:", placeholder="e.g., Cadet Aarav (4512)")
    
    if st.button("Report to Selection Board & Begin 🚀"):
        if name_input.strip():
            st.session_state.name = name_input.strip()
            st.session_state.stage = "oir"
            st.rerun()
        else:
            st.warning("Please enter your name before reporting to the board!")
# ==========================================
# STAGE 1: OIR TEST (Reasoning)
#      !!!Sainik school Ambikapur!!!
# ==========================================
elif st.session_state.stage == "oir":
    st.subheader(f"Stage 1: OIR Test | Cadet {st.session_state.name}")
    st.info("Officer Intelligence Rating checks your logical speed and accuracy.")

    q1 = st.radio(
        "Q1: Find the missing number in the series: 2, 6, 12, 20, 30, ?",
        ["36", "40", "42", "44"]
    )
    
    q2 = st.text_input("Q2: If NORTH is coded as SOUTH, and EAST is coded as WEST, where does the sun rise?")

    q3 = st.radio(
        "Q3: Complete the series: 3, 7, 15, 31, 63, ?",
        ["95", "115", "127", "131"]
    )

    q4 = st.radio(
        "Q4: Which rank does NOT belong with the others?",
        ["Major", "Captain", "Colonel", "Admiral"]
    )

    q5 = st.radio(
        "Q5: A clock shows 3:15. What is the angle between the hour and the minute hand?",
        ["0 degrees", "7.5 degrees", "15 degrees", "30 degrees"]
    )

    q6 = st.radio(
        "Q6: If 5 cadets can dig 5 trenches in 5 days, how many days will 1 cadet take to dig 1 trench?",
        ["1 day", "2.5 days", "5 days", "25 days"]
    )

    q7 = st.radio(
        "Q7: Pointing to a photo, a man said, 'I have no brother or sister, but that man's father is my father's son.' Whose photo is it?",
        ["His own", "His son's", "His father's", "His nephew's"]
    )

    q8 = st.radio(
        "Q8: A walks 10m North, turns right and walks 10m, turns right again and walks 10m. Which direction is he facing now?",
        ["North", "South", "East", "West"]
    )

    q9 = st.radio(
        "Q9: Find the odd number out: 27, 64, 125, 144, 216",
        ["27", "64", "144", "216"]
    )

    q10 = st.radio(
        "Q10: In a row of 40 cadets, Rohan is 11th from the left. What is his position from the right?",
        ["29th", "30th", "31st", "28th"]
    )
    q11 = st.radio("Q11: Complete the letter series: Z, X, U, Q, L, ?", ["F", "G", "H", "E"])
    q12 = st.radio("Q12: A father is 3 times as old as his son. After 12 years, he will be twice as old. What is the son's present age?", ["10", "12", "14", "16"])
    q13 = st.radio("Q13: Which number replaces the question mark: 4, 9, 25, 49, 121, ?", ["144", "169", "196", "225"])
    q14 = st.radio("Q14: A train 150m long is running at 54 km/hr. How many seconds will it take to pass a standing pole?", ["8 seconds", "10 seconds", "12 seconds", "15 seconds"])
    q15 = st.radio("Q15: If 'BRAVE' is coded as 'CSBWF', how is 'PILOT' coded?", ["QJMPU", "QJMPT", "QILPU", "RKNQV"])
    q16 = st.radio("Q16: If 'Water' is called 'Food', 'Food' is called 'Tree', 'Tree' is called 'Sky', where do fruits grow?", ["Food", "Tree", "Sky", "Water"])
    q17 = st.radio("Q17: Find the missing term: 1, 4, 27, 16, 125, 36, ?", ["49", "216", "343", "512"])
    q18 = st.radio("Q18: A man walks 5 km South, turns left and walks 3 km, then turns left again and walks 5 km. How far is he from his starting point?", ["3 km", "5 km", "8 km", "13 km"])
    q19 = st.radio("Q19: Which of the following is the highest gallantry award in peacetime in India?", ["Param Vir Chakra", "Ashoka Chakra", "Kirti Chakra", "Vir Chakra"])
    q20 = st.radio("Q20: If 15th August 2024 was a Thursday, what day of the week was 15th August 2025?", ["Thursday", "Friday", "Saturday", "Sunday"])

    if st.button("Submit OIR Test ➡️"):
        if q11 == "F": st.session_state.score += 10
        if q12 == "12": st.session_state.score += 10
        if q13 == "169": st.session_state.score += 10
        if q14 == "10 seconds": st.session_state.score += 10
        if q15 == "QJMPU": st.session_state.score += 10
        if q16 == "Sky": st.session_state.score += 10
        if q17 == "343": st.session_state.score += 10
        if q18 == "3 km": st.session_state.score += 10
        if q19 == "Ashoka Chakra": st.session_state.score += 10
        if q20 == "Friday": st.session_state.score += 10
        if q1 == "42":
            st.session_state.score += 10
        if q2.strip().lower() == "west":
            st.session_state.score += 10
        
        st.session_state.stage = "srt"
        st.rerun()

# ==========================================
# STAGE 2: SRT (Situation Reaction Test)
#      !!!Sainik school Ambikapur!!!
# ==========================================
elif st.session_state.stage == "srt":
    st.subheader("Stage 2: Situation Reaction Test (SRT)")
    st.info("Choose the most practical, officer-like reaction for each situation. (15 points each)")

    st.write("**Situation 1:** You are going to school for your final exam, and you see an elderly man fall off his bicycle on an empty road. What do you do?")
    s1 = st.radio(
        "Choose the best officer-like reaction (1):",
        [
            "Ignore him because your final exam is more important.",
            "Stop, help him up, give him water, call his family/ambulance, and rush to your exam.",
            "Stay with him the whole day and skip your exam."
        ]
    )
    st.divider()

    st.write("**Situation 2:** While leading a school trekking group, sudden heavy fog blocks the trail and two juniors panic. What do you do?")
    s2 = st.radio(
        "Choose the best officer-like reaction (2):",
        [
            "Scold them for being weak and keep walking fast.",
            "Halt the group at a safe spot, calm everyone down, check compass/map, and move together slowly.",
            "Leave the group behind to go find help alone."
        ]
    )
    st.divider()

    st.write("**Situation 3:** Your best friend asks you to show him answers during a strict school test because he was sick yesterday. What do you do?")
    s3 = st.radio(
        "Choose the best officer-like reaction (3):",
        [
            "Let him copy so your friendship stays strong.",
            "Refuse politely during the test, and help him study extra after school for the next exam.",
            "Complain loudly to the teacher in front of the whole class."
        ]
    )
    st.divider()

    st.write("**Situation 4:** You notice smoke coming out of a locked classroom during lunch break. What is your immediate action?")
    s4 = st.radio(
        "Choose the best officer-like reaction (4):",
        [
            "Run away from the building immediately.",
            "Raise an alarm, alert teachers/staff, cut off the main power switch, and use a fire extinguisher.",
            "Record a video on your phone to show your friends."
        ]
    )
    st.divider()

    st.write("**Situation 5:** You are captain of your school football team. Just 10 minutes before the final match, your star goalkeeper twists his ankle. What do you do?")
    s5 = st.radio(
        "Choose the best officer-like reaction (5):",
        [
            "Forfeit the match since you cannot win without him.",
            "Arrange first-aid for him, put the reserve keeper in goal, motivate the team, and play smart.",
            "Force the injured goalkeeper to play anyway."
        ]
    )
    st.divider()

    st.write("**Situation 6:** While travelling on a train to your SSB center, you realize your wallet containing your ticket and money has been stolen. What do you do?")
    s6 = st.radio(
        "Choose the best officer-like reaction (6):",
        [
            "Get off at the next station and return home.",
            "Inform the TTE and Railway Police immediately, show your call-up letter/ID, and borrow a phone to inform family.",
            "Hide in the washroom until your station arrives."
        ]
    )
    st.divider()

    st.write("**Situation 7:** During a group discussion in SSB, two candidates start shouting aggressively at each other and nobody else gets to speak. What do you do?")
    s7 = st.radio(
        "Choose the best officer-like reaction (7):",
        [
            "Shout even louder than them to make your point.",
            "Stay silent the whole time so you look disciplined.",
            "Wait for a brief pause, intervene politely with facts, and invite quiet members to share their views."
        ]
    )
    st.divider()

    st.write("**Situation 8:** You accidentally break an expensive science lab microscope while cleaning up after class when nobody is watching. What do you do?")
    s8 = st.radio(
        "Choose the best officer-like reaction (8):",
        [
            "Hide it inside the cupboard and leave quietly.",
            "Report the accident honestly to the lab teacher and offer to help fix or replace the damaged part.",
            "Blame it on the previous batch of students."
        ]
    )
    st.divider()

    st.write("**Situation 9:** You find a sealed envelope containing ₹10,000 cash and an Aadhaar card lying near your school gate. What do you do?")
    s9 = st.radio(
        "Choose the best officer-like reaction (9):",
        [
            "Keep the cash and throw away the envelope.",
            "Deposit it safely with the Principal/Police station and trace the owner using the Aadhaar address.",
            "Leave it on the road so you don't get involved."
        ]
    )
    st.divider()

    st.write("**Situation 10:** While cycling home at night, you see electric sparks falling from a broken overhead wire onto a busy street. What do you do?")
    s10 = st.radio(
        "Choose the best officer-like reaction (10):",
        [
            "Try to move the wire away using a wooden stick yourself.",
            "Warn approaching vehicles/pedestrians to stay back, barricade the area from a distance, and call the electricity board.",
            "Cycle past quickly without stopping."
        ]
    )
    st.divider()
    st.write("**Situation 11:** You are organizing your school's Annual Day, and the chief guest's car breaks down 15 km away just 30 minutes before the event. What do you do?")
    s11 = st.radio("Choose the best officer-like reaction (11):", [
        "Cancel the program and send students home.",
        "Immediately arrange an alternate vehicle from school/staff to pick up the guest and adjust the initial schedule.",
        "Keep the audience waiting silently for 2 hours."
    ])
    st.divider()

    st.write("**Situation 12:** Heavy floods cut off electricity and mobile networks in your neighborhood, and an elderly neighbor needs urgent insulin kept cold. What do you do?")
    s12 = st.radio("Choose the best officer-like reaction (12):", [
        "Tell them nothing can be done until power returns.",
        "Collect ice from nearby shops/houses in an insulated flask and coordinate with local volunteers for medical help.",
        "Wait for government rescue boats to arrive the next day."
    ])
    st.divider()

    st.write("**Situation 13:** Your project partner falls seriously ill two days before the inter-school science exhibition where you both have to present. What do you do?")
    s13 = st.radio("Choose the best officer-like reaction (13):", [
        "Withdraw your team's entry from the competition.",
        "Take charge of his portion of the presentation as well, rehearse thoroughly, and represent the school confidently.",
        "Ask the judges to postpone the entire competition."
    ])
    st.divider()

    st.write("**Situation 14:** While swimming in a lake with friends, one of them gets a severe leg cramp in deep water and starts panicking. What do you do?")
    s14 = st.radio("Choose the best officer-like reaction (14):", [
        "Swim away fast to call villagers from the market.",
        "Throw a floating object/rope or approach carefully from behind to tow him safely to shore, then give first aid.",
        "Jump straight in front of him so he can grab onto your neck."
    ])
    st.divider()

    st.write("**Situation 15:** You are House Captain in your hostel, and a heated argument breaks out between two junior cadets over sports equipment late at night. What do you do?")
    s15 = st.radio("Choose the best officer-like reaction (15):", [
        "Punish the entire hostel dormitory.",
        "Separate both cadets calmly, listen to both sides fairly, resolve the issue, and counsel them on brotherhood.",
        "Ignore them and go back to sleep."
    ])
    st.divider()

    st.write("**Situation 16:** While hiking in a forest area, you spot a small unattended campfire starting to spread into dry leaves. What do you do?")
    s16 = st.radio("Choose the best officer-like reaction (16):", [
        "Walk away quickly before anyone blames you.",
        "Smother the flames immediately using sand, mud, and water, ensure no embers remain, and inform forest guards.",
        "Take a selfie near the fire."
    ])
    st.divider()

    st.write("**Situation 17:** During a cross-country race, you are in 2nd place when the runner ahead of you trips and sprains his ankle badly. What do you do?")
    s17 = st.radio("Choose the best officer-like reaction (17):", [
        "Run past him happily to claim 1st place.",
        "Stop to help him off the track to safety, call the medical marshals, and then resume your race.",
        "Quit the race completely."
    ])
    st.divider()

    st.write("**Situation 18:** You receive extra ₹500 change by mistake from a busy shopkeeper near the railway station. What do you do?")
    s18 = st.radio("Choose the best officer-like reaction (18):", [
        "Keep the extra money since it was his mistake.",
        "Return the extra ₹500 immediately to the shopkeeper with a polite smile.",
        "Buy snacks for your friends with the extra cash."
    ])
    st.divider()

    st.write("**Situation 19:** Your school bus gets a flat tire on a lonely highway while returning from an NCC camp, and the driver looks stressed. What do you do?")
    s19 = st.radio("Choose the best officer-like reaction (19):", [
        "Complain loudly about the bus condition.",
        "Keep fellow cadets calm inside the bus, place a warning triangle behind the bus, and assist the driver in changing the wheel.",
        "Start walking alone on the highway."
    ])
    st.divider()

    st.write("**Situation 20:** Two days before your NDA written exam, you get a mild fever and headache. What do you do?")
    s20 = st.radio("Choose the best officer-like reaction (20):", [
        "Skip the exam and wait for next year's attempt.",
        "Consult a doctor immediately, take proper rest and medication, revise key notes lightly, and appear confidently for the exam.",
        "Study all night without sleeping to make up for lost time."
    ])
    if st.button("Submit All 10 Reactions ➡️"):
        # Situation 1
        if "help him up" in s1: st.session_state.score += 15
        elif "whole day" in s1: st.session_state.score += 5

        # Situation 2
        if "Halt the group" in s2: st.session_state.score += 15
        elif "Leave the group" in s2: st.session_state.score += 5

        # Situation 3
        if "Refuse politely" in s3: st.session_state.score += 15
        elif "Complain loudly" in s3: st.session_state.score += 5

        # Situation 4
        if "Raise an alarm" in s4: st.session_state.score += 15
        elif "Run away" in s4: st.session_state.score += 5

        # Situation 5
        if "Arrange first-aid" in s5: st.session_state.score += 15
        elif "Forfeit" in s5: st.session_state.score += 5

        # Situation 6
        if "Inform the TTE" in s6: st.session_state.score += 15
        elif "Get off" in s6: st.session_state.score += 5

        # Situation 7
        if "Wait for a brief pause" in s7: st.session_state.score += 15
        elif "Stay silent" in s7: st.session_state.score += 5

        # Situation 8
        if "Report the accident" in s8: st.session_state.score += 15
        elif "Hide it" in s8: st.session_state.score += 5

        # Situation 9
        if "Deposit it safely" in s9: st.session_state.score += 15
        elif "Leave it" in s9: st.session_state.score += 5

        # Situation 10
        if "Warn approaching" in s10: st.session_state.score += 15
        elif "Cycle past" in s10: st.session_state.score += 5

        if "Immediately arrange" in s11: st.session_state.score += 15
        elif "Keep the audience" in s11: st.session_state.score += 5

        if "Collect ice" in s12: st.session_state.score += 15
        elif "Wait for government" in s12: st.session_state.score += 5

        if "Take charge" in s13: st.session_state.score += 15
        elif "Ask the judges" in s13: st.session_state.score += 5

        if "Throw a floating" in s14: st.session_state.score += 15
        elif "Swim away" in s14: st.session_state.score += 5

        if "Separate both" in s15: st.session_state.score += 15
        elif "Punish the entire" in s15: st.session_state.score += 5

        if "Smother the flames" in s16: st.session_state.score += 15
        elif "Walk away" in s16: st.session_state.score += 5

        if "Stop to help" in s17: st.session_state.score += 15
        elif "Quit the race" in s17: st.session_state.score += 5

        if "Return the extra" in s18: st.session_state.score += 15

        if "Keep fellow cadets" in s19: st.session_state.score += 15
        elif "Start walking" in s19: st.session_state.score += 5

        if "Consult a doctor" in s20: st.session_state.score += 15
        elif "Study all night" in s20: st.session_state.score += 5
            
        st.session_state.stage = "ppdt"
        st.rerun()
# ==========================================
# STAGE 3: PPDT (Timed Observation Test)
#      !!!Sainik school Ambikapur!!!
# ==========================================
elif st.session_state.stage == "ppdt":
    st.subheader("Stage 3: PPDT Observation Challenge (10 Questions)")
    st.write("Click each button below to view a scene for **4 seconds**. Memorize every detail! (10 points each)")

    # Track which scenes have been flashed
    for i in range(1, 11):
        if f"ppdt_seen_{i}" not in st.session_state:
            st.session_state[f"ppdt_seen_{i}"] = False

    # --- SCENE 1 (Questions 1 & 2) ---
    st.markdown("### Scene 1")
    if not st.session_state.ppdt_seen_1:
        if st.button("👁️ Flash Scene 1 (4 Seconds)"):
            placeholder1 = st.empty()
            placeholder1.warning("📸 **SCENE 1:** 3 students, 1 broken wooden bridge, heavy rain, and a red school bag floating in the river.")
            time.sleep(4)
            placeholder1.empty()
            st.session_state.ppdt_seen_1 = True
            st.rerun()
    else:
        st.success("Scene 1 Time's up! Answer from memory:")
        q1 = st.number_input("1. How many students were in Scene 1?", min_value=0, max_value=20, step=1)
        q2 = st.text_input("2. What color was the school bag?")
    st.divider()

    # --- SCENE 2 (Questions 3 & 4) ---
    st.markdown("### Scene 2")
    if not st.session_state.ppdt_seen_2:
        if st.button("👁️ Flash Scene 2 (4 Seconds)"):
            placeholder2 = st.empty()
            placeholder2.warning("📸 **SCENE 2:** 4 villagers carrying 2 injured hikers on a bamboo stretcher near a mountain temple at sunset.")
            time.sleep(4)
            placeholder2.empty()
            st.session_state.ppdt_seen_2 = True
            st.rerun()
    else:
        st.success("Scene 2 Time's up! Answer from memory:")
        q3 = st.number_input("3. How many villagers were carrying the stretcher?", min_value=0, max_value=20, step=1)
        q4 = st.text_input("4. What material was the stretcher made of?")
    st.divider()

    # --- SCENE 3 (Questions 5 & 6) ---
    st.markdown("### Scene 3")
    if not st.session_state.ppdt_seen_3:
        if st.button("👁️ Flash Scene 3 (4 Seconds)"):
            placeholder3 = st.empty()
            placeholder3.warning("📸 **SCENE 3:** 2 cadets repairing a punctured jeep tire on a desert highway while 1 officer checks a map.")
            time.sleep(4)
            placeholder3.empty()
            st.session_state.ppdt_seen_3 = True
            st.rerun()
    else:
        st.success("Scene 3 Time's up! Answer from memory:")
        q5 = st.number_input("5. How many cadets were repairing the tire?", min_value=0, max_value=20, step=1)
        q6 = st.text_input("6. Where was the jeep stranded? (e.g., forest, desert, snow)")
    st.divider()

    # --- SCENE 4 (Questions 7 & 8) ---
    st.markdown("### Scene 4")
    if not st.session_state.ppdt_seen_4:
        if st.button("👁️ Flash Scene 4 (4 Seconds)"):
            placeholder4 = st.empty()
            placeholder4.warning("📸 **SCENE 4:** 5 NCC cadets planting 12 saplings along a railway track while a station master waves a green flag.")
            time.sleep(4)
            placeholder4.empty()
            st.session_state.ppdt_seen_4 = True
            st.rerun()
    else:
        st.success("Scene 4 Time's up! Answer from memory:")
        q7 = st.number_input("7. How many saplings were being planted?", min_value=0, max_value=20, step=1)
        q8 = st.text_input("8. What color flag was the station master waving?")
    st.divider()

    # --- SCENE 5 (Questions 9 & 10) ---
    st.markdown("### Scene 5")
    if not st.session_state.ppdt_seen_5:
        if st.button("👁️ Flash Scene 5 (4 Seconds)"):
            placeholder5 = st.empty()
            placeholder5.warning("📸 **SCENE 5:** 6 firefighters rescuing a white dog from the 3rd floor balcony of a burning apartment building.")
            time.sleep(4)
            placeholder5.empty()
            st.session_state.ppdt_seen_5 = True
            st.rerun()
    else:
        st.success("Scene 5 Time's up! Answer from memory:")
        q9 = st.number_input("9. How many firefighters were in Scene 5?", min_value=0, max_value=20, step=1)
        q10 = st.text_input("10. What color was the dog?")
    st.divider()
    st.markdown("### Scene 6")
    if not st.session_state.ppdt_seen_6:
        if st.button("👁️ Flash Scene 6 (4 Seconds)"):
            p6 = st.empty()
            p6.warning("📸 **SCENE 6:** 7 fishermen pulling a heavy blue boat ashore before an approaching cyclone at dawn.")
            time.sleep(4)
            p6.empty()
            st.session_state.ppdt_seen_6 = True
            st.rerun()
    else:
        st.success("Scene 6 Time's up! Answer from memory:")
        q11 = st.number_input("11. How many fishermen were pulling the boat?", min_value=0, max_value=20, step=1)
        q12 = st.text_input("12. What color was the boat?")
    st.divider()

    st.markdown("### Scene 7")
    if not st.session_state.ppdt_seen_7:
        if st.button("👁️ Flash Scene 7 (4 Seconds)"):
            p7 = st.empty()
            p7.warning("📸 **SCENE 7:** 2 doctors examining 8 school children inside a yellow mobile medical van in a remote village.")
            time.sleep(4)
            p7.empty()
            st.session_state.ppdt_seen_7 = True
            st.rerun()
    else:
        st.success("Scene 7 Time's up! Answer from memory:")
        q13 = st.number_input("13. How many children were being examined?", min_value=0, max_value=20, step=1)
        q14 = st.text_input("14. What color was the medical van?")
    st.divider()

    st.markdown("### Scene 8")
    if not st.session_state.ppdt_seen_8:
        if st.button("👁️ Flash Scene 8 (4 Seconds)"):
            p8 = st.empty()
            p8.warning("📸 **SCENE 8:** 4 mountaineers pitching 2 orange tents on a snowy ridge while 1 helicopter flies overhead.")
            time.sleep(4)
            p8.empty()
            st.session_state.ppdt_seen_8 = True
            st.rerun()
    else:
        st.success("Scene 8 Time's up! Answer from memory:")
        q15 = st.number_input("15. How many mountaineers were in Scene 8?", min_value=0, max_value=20, step=1)
        q16 = st.text_input("16. What color were the tents?")
    st.divider()

    st.markdown("### Scene 9")
    if not st.session_state.ppdt_seen_9:
        if st.button("👁️ Flash Scene 9 (4 Seconds)"):
            p9 = st.empty()
            p9.warning("📸 **SCENE 9:** 9 Sainik School cadets cleaning a stone monument while 1 teacher distributes steel water bottles.")
            time.sleep(4)
            p9.empty()
            st.session_state.ppdt_seen_9 = True
            st.rerun()
    else:
        st.success("Scene 9 Time's up! Answer from memory:")
        q17 = st.number_input("17. How many cadets were cleaning the monument?", min_value=0, max_value=20, step=1)
        q18 = st.text_input("18. What material were the water bottles made of?")
    st.divider()

    st.markdown("### Scene 10")
    if not st.session_state.ppdt_seen_10:
        if st.button("👁️ Flash Scene 10 (4 Seconds)"):
            p10 = st.empty()
            p10.warning("📸 **SCENE 10:** 3 engineers inspecting a cracked concrete dam wall with binoculars during a sunny morning.")
            time.sleep(4)
            p10.empty()
            st.session_state.ppdt_seen_10 = True
            st.rerun()
    else:
        st.success("Scene 10 Time's up! Answer from memory:")
        q19 = st.number_input("19. How many engineers were inspecting the dam?", min_value=0, max_value=20, step=1)
        q20 = st.text_input("20. What instrument were they using to inspect the wall?")

    # Submit button appears once all 10 scenes are viewed
    if (st.session_state.ppdt_seen_1 and st.session_state.ppdt_seen_2 and 
        st.session_state.ppdt_seen_3 and st.session_state.ppdt_seen_4 and 
        st.session_state.ppdt_seen_5 and st.session_state.ppdt_seen_6 and 
        st.session_state.ppdt_seen_7 and st.session_state.ppdt_seen_8 and 
        st.session_state.ppdt_seen_9 and st.session_state.ppdt_seen_10):
        
        if st.button("Submit All 20 Observations ➡️"):
            if q1 == 3: st.session_state.score += 10
            if "red" in q2.strip().lower(): st.session_state.score += 10
            if q3 == 4: st.session_state.score += 10
            if "bamboo" in q4.strip().lower(): st.session_state.score += 10
            if q5 == 2: st.session_state.score += 10
            if "desert" in q6.strip().lower(): st.session_state.score += 10
            if q7 == 12: st.session_state.score += 10
            if "green" in q8.strip().lower(): st.session_state.score += 10
            if q9 == 6: st.session_state.score += 10
            if "white" in q10.strip().lower(): st.session_state.score += 10
            if q11 == 7: st.session_state.score += 10
            if "blue" in q12.strip().lower(): st.session_state.score += 10
            if q13 == 8: st.session_state.score += 10
            if "yellow" in q14.strip().lower(): st.session_state.score += 10
            if q15 == 4: st.session_state.score += 10
            if "orange" in q16.strip().lower(): st.session_state.score += 10
            if q17 == 9: st.session_state.score += 10
            if "steel" in q18.strip().lower(): st.session_state.score += 10
            if q19 == 3: st.session_state.score += 10
            if "binocular" in q20.strip().lower(): st.session_state.score += 10
            
            st.session_state.stage = "wat"
            st.rerun()
    else:
        st.warning("Flash all 10 scenes above to unlock the Submit button!")
# ==========================================
# STAGE 4: WAT (Word Association Test)
#      !!!Sainik school Ambikapur!!!
# ==========================================
elif st.session_state.stage == "wat":
    st.subheader("Stage 4: Word Association Test (WAT)")
    st.write("Write a positive, action-oriented sentence for each of the 10 words below: (10 points each)")
    
    st.markdown("### 1. Word: **FAILURE**")
    w1 = st.text_input("Sentence 1:", placeholder="e.g., Failure is the stepping stone to success.")

    st.markdown("### 2. Word: **COURAGE**")
    w2 = st.text_input("Sentence 2:", placeholder="e.g., Courage helps a leader face tough challenges.")

    st.markdown("### 3. Word: **DANGER**")
    w3 = st.text_input("Sentence 3:", placeholder="e.g., Calm planning overcomes every danger.")

    st.markdown("### 4. Word: **TEAMWORK**")
    w4 = st.text_input("Sentence 4:", placeholder="e.g., Teamwork turns difficult missions into victory.")

    st.markdown("### 5. Word: **DEFEAT**")
    w5 = st.text_input("Sentence 5:", placeholder="e.g., Every defeat teaches a valuable lesson for future wins.")

    st.markdown("### 6. Word: **RESPONSIBILITY**")
    w6 = st.text_input("Sentence 6:", placeholder="e.g., Accepting responsibility builds true character.")

    st.markdown("### 7. Word: **FEAR**")
    w7 = st.text_input("Sentence 7:", placeholder="e.g., Determination conquers fear in critical moments.")

    st.markdown("### 8. Word: **DISCIPLINE**")
    w8 = st.text_input("Sentence 8:", placeholder="e.g., Self-discipline is the foundation of excellence.")

    st.markdown("### 9. Word: **CHALLENGE**")
    w9 = st.text_input("Sentence 9:", placeholder="e.g., Cadets welcome every challenge with confidence.")

    st.markdown("### 10. Word: **PRESSURE**")
    w10 = st.text_input("Sentence 10:", placeholder="e.g., Sharp focus turns pressure into peak performance.")

    if st.button("Finish SSB & View Results 🏆"):
        negative_words = ["quit", "give up", "end", "impossible", "useless", "afraid", "never", "weak"]
        all_sentences = [w1, w2, w3, w4, w5, w6, w7, w8, w9, w10]

        for s in all_sentences:
            if len(s.split()) >= 3 and not any(word in s.lower() for word in negative_words):
                st.session_state.score += 10
            
        st.session_state.stage = "result"
        st.rerun()

# ==========================================
# STAGE 5: ULTIMATE SSB BOARD RESULT & CERTIFICATE
# ==========================================
elif st.session_state.stage == "result":
    import random
    from datetime import datetime

    total = st.session_state.score
    max_score = 900  # 200 (OIR) + 300 (SRT) + 200 (PPDT) + 200 (WAT)
    pct = round((total / max_score) * 100, 1)

    # Generate consistent Chest Number & Date once per result view
    if "chest_no" not in st.session_state:
        st.session_state.chest_no = random.randint(1, 45)
    if "dossier_id" not in st.session_state:
        st.session_state.dossier_id = f"SSA-{datetime.now().year}-{random.randint(1000, 9999)}"
    today_str = datetime.now().strftime("%d %b %Y")

    if total >= 675:
        st.balloons()
        verdict = "RECOMMENDED (+)"
        badge_color = "#22c55e"
        border_color = "#4ade80"
        wing_allotted = "✈️ INDIAN AIR FORCE — FLYING BRANCH (NDA)"
        rank_title = "FUTURE FLYING OFFICER"
        title_msg = "PLUS (+) SIGN AWARDED — FIT FOR COMMISSION"
        strength = "Decisive Leadership, Sharp Situational Awareness & High Emotional Stamina"
        focus_area = "Maintain physical fitness and current affairs sharpness for Medicals & Merit List."
        remarks = f"Outstanding demonstration of Officer Like Qualities (OLQs) across all 80 tests! {st.session_state.name} of {st.session_state.house} has brought immense pride to Sainik School Ambikapur."
    elif total >= 450:
        verdict = "CONFERENCE OUT"
        badge_color = "#f59e0b"
        border_color = "#fbbf24"
        wing_allotted = "🛡️ RESERVE OFFICER POOL — NDA / TES"
        rank_title = "SENIOR CADET UNDER TRAINING"
        title_msg = "BORDERLINE PERFORMANCE — HIGH POTENTIAL"
        strength = "Strong Moral Integrity & Good Practical Reasoning"
        focus_area = "Improve rapid observation recall (PPDT) and speed of reaction under pressure."
        remarks = f"Commendable effort across 80 questions! You reached the Conference room with solid OLQs—sharpen your rapid observation to convert your next attempt into a Plus (+)."
    else:
        verdict = "SCREENED OUT"
        badge_color = "#ef4444"
        border_color = "#f87171"
        wing_allotted = "🧭 FOUNDATION TRAINING WING"
        rank_title = "CADET IN PREPARATION"
        title_msg = "NEEDS FURTHER PRACTICE"
        strength = "Willingness to Attempt & Self-Discipline"
        focus_area = "Practice daily OIR reasoning puzzles, quick SRT decisions, and positive WAT framing."
        remarks = f"Every future officer starts with persistence. Keep practicing daily reasoning, quick reactions, and positive thinking at Sainik School Ambikapur!"

    # --- OFFICIAL BOARD MERIT CERTIFICATE CARD ---
    st.markdown(f"""
        <div style="
            background: linear-gradient(145deg, rgba(6, 18, 38, 0.94), rgba(13, 35, 70, 0.96));
            border: 3px solid {border_color};
            border-radius: 18px;
            padding: 28px;
            text-align: center;
            box-shadow: 0 0 32px rgba(56, 189, 248, 0.4);
            margin-bottom: 20px;
        ">
            <div style="display: flex; justify-content: space-between; color: #94a3b8; font-size: 0.85rem; margin-bottom: 8px;">
                <span>DOSSIER ID: <strong style="color:#38bdf8;">{st.session_state.dossier_id}</strong></span>
                <span>CHEST NO: <strong style="color:#38bdf8;">#{st.session_state.chest_no}</strong></span>
                <span>DATE: <strong style="color:#38bdf8;">{today_str}</strong></span>
            </div>
            <p style="color: #38bdf8; letter-spacing: 3px; font-size: 0.9rem; margin-bottom: 4px;">
                🇮🇳 SERVICES SELECTION BOARD • FINAL CONFERENCE DOSSIER 🇮🇳
            </p>
            <h2 style="color: #ffffff !important; margin-top: 0; margin-bottom: 4px; font-size: 1.85rem;">
                SAINIK SCHOOL AMBIKAPUR
            </h2>
            <p style="color: #cbd5e1; font-style: italic; margin-bottom: 14px;">
                "_"CHARAIVETI-CHARAIVETI"_"
            </p>
            <hr style="border-color: rgba(255,255,255,0.2); margin: 14px 0;">
            <p style="color: #94a3b8; font-size: 0.9rem; margin-bottom: 2px;">CANDIDATE NAME • HOUSE • DESIGNATION</p>
            <h3 style="color: #38bdf8 !important; font-size: 1.55rem; margin-top: 0; margin-bottom: 4px;">
                {st.session_state.name.upper()} • {st.session_state.house.upper()}
            </h3>
            <p style="color: #e2e8f0; font-size: 0.95rem; letter-spacing: 1.2px; margin-bottom: 10px;">
                {rank_title} | {wing_allotted}
            </p>
            <div style="
                display: inline-block;
                background-color: {badge_color};
                color: #041024;
                font-weight: 900;
                font-size: 1.4rem;
                padding: 10px 30px;
                border-radius: 50px;
                margin: 12px 0;
                letter-spacing: 1.5px;
                box-shadow: 0 4px 18px rgba(0,0,0,0.45);
            ">
                {verdict}
            </div>
            <p style="color: #f8fafc; font-weight: bold; letter-spacing: 1px; margin-top: 6px;">
                {title_msg}
            </p>
            <p style="color: #cbd5e1; font-size: 1.02rem; max-width: 620px; margin: 12px auto 0 auto;">
                {remarks}
            </p>
        </div>
    """, unsafe_allow_html=True)

    # --- 4 METRIC CARDS ---
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Board Score", f"{total} / {max_score}")
    m2.metric("OLQ Rating", f"{pct}%")
    m3.metric("Chest No.", f"#{st.session_state.chest_no}")
    m4.metric("Questions", "80 / 80")

    st.divider()

    # --- PSYCHOLOGICAL & OLQ FACTOR BREAKDOWN ---
    st.subheader("📊 Officer Like Qualities (OLQ) Profile")
    c1, c2 = st.columns(2)
    with c1:
        st.write("**🧠 Factor I: Planning & Organizing**")
        st.progress(min(1.0, (pct / 100) + 0.05))
        st.write("**🤝 Factor II: Social Adjustment**")
        st.progress(min(1.0, (pct / 100)))
    with c2:
        st.write("**⚡ Factor III: Social Effectiveness**")
        st.progress(min(1.0, max(0.1, (pct / 100) - 0.03)))
        st.write("**🔥 Factor IV: Dynamic (Courage & Stamina)**")
        st.progress(min(1.0, (pct / 100) + 0.04))

    st.divider()

    # --- BOARD PRESIDENT'S PERSONALIZED FEEDBACK ---
    st.subheader("🎙️ Board President's Assessment Notes")
    fb1, fb2 = st.columns(2)
    with fb1:
        st.success(f"**✅ Key OLQ Strength:**\n\n{strength}")
    with fb2:
        st.info(f"**🎯 Next Mission Focus:**\n\n{focus_area}")

    # --- DOWNLOADABLE OFFICIAL CERTIFICATE FILE ---
    cert_text = f"""============================================================
       SERVICES SELECTION BOARD — OFFICIAL RESULT DOSSIER
                  SAINIK SCHOOL AMBIKAPUR
============================================================
Dossier ID   : {st.session_state.dossier_id}
Date         : {today_str}
Chest Number : #{st.session_state.chest_no}
Cadet Name   : {st.session_state.name}
House        : {st.session_state.house}
------------------------------------------------------------
Total Score  : {total} / {max_score} ({pct}%)
Final Verdict: {verdict}
Designation  : {rank_title}
Service Wing : {wing_allotted}
------------------------------------------------------------
BOARD PRESIDENT REMARKS:
{remarks}

KEY STRENGTH : {strength}
FOCUS AREA   : {focus_area}
============================================================
         "CHARAIVETI-CHARAIVETI"
============================================================
"""

    col_dl, col_rs = st.columns(2)
    with col_dl:
        st.download_button(
            label="📥 Download Official Merit Dossier",
            data=cert_text,
            file_name=f"SSB_Dossier_{st.session_state.name.replace(' ', '_')}.txt",
            mime="text/plain"
        )
    with col_rs:
        if st.button("🔄 Report Again for New SSB Attempt"):
            st.session_state.stage = "welcome"
            st.session_state.score = 0
            if "chest_no" in st.session_state:
                del st.session_state.chest_no
            if "dossier_id" in st.session_state:
                del st.session_state.dossier_id
            for i in range(1, 11):
                st.session_state[f"ppdt_seen_{i}"] = False
            st.rerun()


