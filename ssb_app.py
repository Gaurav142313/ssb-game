import streamlit as st
import time
import random

# --- PAGE SETUP ---
st.set_page_config(page_title="SSB Cadet Simulator", page_icon="🎖️", layout="centered")

# --- QUESTION BANKS ---
OIR_BANK = [
    {
        "q": "Find the missing number in the series: 2, 6, 12, 20, 30, ?",
        "options": ["36", "40", "42", "44"],
        "ans": "42"
    },
    {
        "q": "If NORTH is coded as SOUTH, and EAST is coded as WEST, where does the sun rise?",
        "options": ["North", "South", "East", "West"],
        "ans": "West"
    },
    {
        "q": "Pointing to a photograph, a man said, 'I have no brother or sister, but that man's father is my father's son.' Whose photograph is it?",
        "options": ["His own", "His son's", "His father's", "His nephew's"],
        "ans": "His son's"
    },
    {
        "q": "Which word does NOT belong with the others?",
        "options": ["Major", "Captain", "Colonel", "Admiral"],
        "ans": "Admiral"
    },
    {
        "q": "A clock shows 3:15. What is the angle between the hour and the minute hand?",
        "options": ["0 degrees", "7.5 degrees", "15 degrees", "30 degrees"],
        "ans": "7.5 degrees"
    }
]

SRT_BANK = [
    {
        "situation": "You are going to school for your final exam, and you see an elderly man fall off his bicycle on an empty road. What do you do?",
        "options": [
            "Ignore him because your final exam is more important.",
            "Stop, help him up, give him water, call his family/ambulance, and rush to your exam.",
            "Stay with him the whole day and skip your exam."
        ],
        "best": "Stop, help him up, give him water, call his family/ambulance, and rush to your exam.",
        "mid": "Stay with him the whole day and skip your exam."
    },
    {
        "situation": "While leading a school trekking group, sudden heavy fog blocks the trail and two juniors panic. What do you do?",
        "options": [
            "Scold them for being weak and keep walking fast.",
            "Halt the group at a safe spot, calm everyone down, check compass/map, and move together slowly.",
            "Leave the group behind to go find help alone."
        ],
        "best": "Halt the group at a safe spot, calm everyone down, check compass/map, and move together slowly.",
        "mid": "Leave the group behind to go find help alone."
    },
    {
        "situation": "Your best friend asks you to show him answers during a strict school test because he was sick yesterday. What do you do?",
        "options": [
            "Let him copy so your friendship stays strong.",
            "Refuse politely during the test, and help him study extra after school for the next exam.",
            "Complain loudly to the teacher in front of the whole class."
        ],
        "best": "Refuse politely during the test, and help him study extra after school for the next exam.",
        "mid": "Complain loudly to the teacher in front of the whole class."
    },
    {
        "situation": "You notice smoke coming out of a locked classroom during lunch break. What is your immediate action?",
        "options": [
            "Run away from the building immediately.",
            "Raise an alarm, alert teachers/staff, cut off the main power switch, and use a fire extinguisher.",
            "Record a video on your phone to show your friends."
        ],
        "best": "Raise an alarm, alert teachers/staff, cut off the main power switch, and use a fire extinguisher.",
        "mid": "Run away from the building immediately."
    }
]

PPDT_BANK = [
    {
        "scene": "📸 **SCENE:** 3 students, 1 broken wooden bridge, heavy rain, and a red school bag floating in the river.",
        "q1": "How many students were in the scene?",
        "ans1": 3,
        "q2": "What color was the school bag?",
        "ans2": "red"
    },
    {
        "scene": "📸 **SCENE:** 4 villagers carrying 2 injured hikers on a bamboo stretcher near a mountain temple at sunset.",
        "q1": "How many villagers were carrying the stretcher?",
        "ans1": 4,
        "q2": "What was the stretcher made of?",
        "ans2": "bamboo"
    },
    {
        "scene": "📸 **SCENE:** 2 cadets repairing a punctured jeep tire on a desert highway while 1 officer checks a map.",
        "q1": "How many cadets were repairing the tire?",
        "ans1": 2,
        "q2": "Where was the jeep stranded? (e.g., forest, desert, snow)",
        "ans2": "desert"
    }
]

WAT_BANK = ["FAILURE", "COURAGE", "DANGER", "TEAMWORK", "DEFEAT", "RESPONSIBILITY", "CHALLENGE"]

# --- INITIALIZE SESSION STATE ---
if "stage" not in st.session_state:
    st.session_state.stage = "welcome"
if "score" not in st.session_state:
    st.session_state.score = 0
if "name" not in st.session_state:
    st.session_state.name = ""

# Pick random questions once per game session
if "oir_qs" not in st.session_state:
    st.session_state.oir_qs = random.sample(OIR_BANK, 4)
if "srt_qs" not in st.session_state:
    st.session_state.srt_qs = random.sample(SRT_BANK, 3)
if "ppdt_q" not in st.session_state:
    st.session_state.ppdt_q = random.choice(PPDT_BANK)
if "wat_words" not in st.session_state:
    st.session_state.wat_words = random.sample(WAT_BANK, 3)

# --- HEADER ---
st.title("🎖️ SSB Cadet Simulator")
st.markdown("Test your **Officer Like Qualities (OLQs)** across OIR, SRT, PPDT, and WAT!")
st.divider()

# ==========================================
# STAGE 0: WELCOME SCREEN
# ==========================================
if st.session_state.stage == "welcome":
    st.subheader("Welcome to the Services Selection Board")
    st.write("You will face **4 OIR puzzles**, **3 SRT situations**, **1 PPDT memory flash**, and **3 WAT words**.")
    name_input = st.text_input("Enter your name, Cadet:", placeholder="e.g., Aarav")
    
    if st.button("Start 5-Day SSB Journey 🚀"):
        if name_input.strip():
            st.session_state.name = name_input.strip()
            st.session_state.stage = "oir"
            st.rerun()
        else:
            st.warning("Please enter your name before reporting to the board!")

# ==========================================
# STAGE 1: OIR TEST (4 Questions)
# ==========================================
elif st.session_state.stage == "oir":
    st.subheader(f"Stage 1: OIR Test | Cadet {st.session_state.name}")
    st.info("Solve all 4 Officer Intelligence Rating questions (10 points each).")

    user_oir_answers = []
    for i, item in enumerate(st.session_state.oir_qs):
        ans = st.radio(f"Q{i+1}: {item['q']}", item["options"], key=f"oir_{i}")
        user_oir_answers.append(ans)
        st.write("")

    if st.button("Submit OIR Test ➡️"):
        for i, item in enumerate(st.session_state.oir_qs):
            if user_oir_answers[i] == item["ans"]:
                st.session_state.score += 10
        st.session_state.stage = "srt"
        st.rerun()

# ==========================================
# STAGE 2: SRT (3 Situations)
# ==========================================
elif st.session_state.stage == "srt":
    st.subheader("Stage 2: Situation Reaction Test (SRT)")
    st.info("Choose the most practical, officer-like action for all 3 situations (15 points each).")

    user_srt_answers = []
    for i, item in enumerate(st.session_state.srt_qs):
        st.markdown(f"**Situation {i+1}:** {item['situation']}")
        ans = st.radio("Your Reaction:", item["options"], key=f"srt_{i}")
        user_srt_answers.append(ans)
        st.divider()

    if st.button("Submit Reactions ➡️"):
        for i, item in enumerate(st.session_state.srt_qs):
            if user_srt_answers[i] == item["best"]:
                st.session_state.score += 15
            elif user_srt_answers[i] == item["mid"]:
                st.session_state.score += 5
        st.session_state.stage = "ppdt"
        st.rerun()

# ==========================================
# STAGE 3: PPDT (Timed Observation Test)
# ==========================================
elif st.session_state.stage == "ppdt":
    st.subheader("Stage 3: PPDT Observation Challenge")
    st.write("Click the button below to view a scene for **5 seconds**. Memorize every detail! (10 points each)")

    if "ppdt_seen" not in st.session_state:
        st.session_state.ppdt_seen = False

    scene_data = st.session_state.ppdt_q

    if not st.session_state.ppdt_seen:
        if st.button("👁️ Flash Scene (5 Seconds)"):
            placeholder = st.empty()
            placeholder.warning(scene_data["scene"])
            time.sleep(5)
            placeholder.empty()
            st.session_state.ppdt_seen = True
            st.rerun()
    else:
        st.success("Time's up! Answer from memory:")
        ans1 = st.number_input(f"1. {scene_data['q1']}", min_value=0, max_value=15, step=1)
        ans2 = st.text_input(f"2. {scene_data['q2']}")

        if st.button("Submit Observation ➡️"):
            if ans1 == scene_data["ans1"]:
                st.session_state.score += 10
            if scene_data["ans2"] in ans2.strip().lower():
                st.session_state.score += 10
            
            st.session_state.stage = "wat"
            st.rerun()

# ==========================================
# STAGE 4: WAT (3 Words)
# ==========================================
elif st.session_state.stage == "wat":
    st.subheader("Stage 4: Word Association Test (WAT)")
    st.write("Write a positive, action-oriented sentence for each of the 3 words below (10 points each):")

    sentences = []
    for i, word in enumerate(st.session_state.wat_words):
        st.markdown(f"#### {i+1}. Word: **{word}**")
        s = st.text_input(f"Sentence for {word}:", key=f"wat_{i}", placeholder="Write a positive thought...")
        sentences.append(s)

    if st.button("Finish SSB & View Results 🏆"):
        negative_words = ["quit", "give up", "impossible", "useless", "afraid", "run away", "never"]


