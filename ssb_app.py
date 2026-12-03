import streamlit as st
import time

# --- PAGE SETUP ---
st.set_page_config(page_title="SSB Cadet Simulator(Sainik school Ambikapur)", page_icon="🎖️", layout="centered")

# Initialize memory (Session State) so Streamlit remembers your score and progress
if "stage" not in st.session_state:
    st.session_state.stage = "welcome"
if "score" not in st.session_state:
    st.session_state.score = 0
if "name" not in st.session_state:
    st.session_state.name = ""

# --- HEADER ---
st.title("🎖️ SSB Cadet Simulator(SSAP)")
st.markdown("Test your **Officer Like Qualities (OLQs)** across OIR, SRT, PPDT, and WAT!")
st.divider()

# ==========================================
# STAGE 0: WELCOME SCREEN
#      !!!Sainik school Ambikapur!!!
# ==========================================
if st.session_state.stage == "welcome":
    st.subheader("Welcome to the Services Selection Board")
    name_input = st.text_input("Enter your name, Cadet:", placeholder="e.g., Aarav")
    
    if st.button("Start 5-Day SSB Journey 🚀"):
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

    if st.button("Submit OIR Test ➡️"):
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
    st.write("**Situation:** You are going to school for your final exam, and you see an elderly man fall off his bicycle on an empty road. What do you do?")

    choice = st.radio(
        "Choose the best officer-like reaction:",
        [
            "Ignore him because your final exam is more important.",
            "Stop, help him up, give him water, call his family/ambulance, and rush to your exam.",
            "Stay with him the whole day and skip your exam."
        ]
    )

    if st.button("Submit Reaction ➡️"):
        if "help him up" in choice:
            st.session_state.score += 15
        elif "whole day" in choice:
            st.session_state.score += 5
            
        st.session_state.stage = "ppdt"
        st.rerun()

# ==========================================
# STAGE 3: PPDT (Timed Observation Test)
#      !!!Sainik school Ambikapur!!!
# ==========================================
elif st.session_state.stage == "ppdt":
    st.subheader("Stage 3: PPDT Observation Challenge")
    st.write("Click the button below to view a scene for **4 seconds**. Memorize every detail!")

    # Track if the flash has already happened
    if "ppdt_seen" not in st.session_state:
        st.session_state.ppdt_seen = False

    if not st.session_state.ppdt_seen:
        if st.button("👁️ Flash Scene (4 Seconds)"):
            placeholder = st.empty()
            placeholder.warning("📸 **SCENE:** 3 students, 1 broken wooden bridge, heavy rain, and a red school bag floating in the river.")
            time.sleep(4)
            placeholder.empty()
            st.session_state.ppdt_seen = True
            st.rerun()
    else:
        st.success("Time's up! Answer from memory:")
        ans_students = st.number_input("1. How many students were in the scene?", min_value=0, max_value=10, step=1)
        ans_bag = st.text_input("2. What color was the school bag?")

        if st.button("Submit Observation ➡️"):
            if ans_students == 3:
                st.session_state.score += 10
            if "red" in ans_bag.strip().lower():
                st.session_state.score += 10
            
            st.session_state.stage = "wat"
            st.rerun()

# ==========================================
# STAGE 4: WAT (Word Association Test)
#      !!!Sainik school Ambikapur!!!
# ==========================================
elif st.session_state.stage == "wat":
    st.subheader("Stage 4: Word Association Test (WAT)")
    st.write("Write a positive, action-oriented sentence for the word below:")
    
    st.markdown("### Word: **FAILURE**")
    sentence = st.text_input("Your Sentence:", placeholder="e.g., Failure is the stepping stone to success.")

    if st.button("Finish SSB & View Results 🏆"):
        # Reward writing a meaningful sentence without negative quitter words
        negative_words = ["quit", "give up", "end", "impossible", "useless"]
        if len(sentence.split()) >= 3 and not any(word in sentence.lower() for word in negative_words):
            st.session_state.score += 10
            
        st.session_state.stage = "result"
        st.rerun()

# ==========================================
# STAGE 5: FINAL SCORECARD
#      !!!Sainik school Ambikapur!!!
# ==========================================
elif st.session_state.stage == "result":
    st.balloons()
    st.subheader(f"📋 Final Board Result: Cadet {st.session_state.name}")
    
    total = st.session_state.score
    st.metric(label="Total SSB Score", value=f"{total} / 65")

    if total >= 50:
        st.success("🎉 **RECOMMENDED!** You demonstrated strong Officer Like Qualities (OLQs). Chest Number 1!")
    elif total >= 30:
        st.warning("⚠️ **CONFERENCE OUT.** Very close! Brush up on your observation and quick reasoning.")
    else:
        st.error("❌ **SCREENED OUT.** Keep practicing daily and try again, Cadet!")

    if st.button("🔄 Restart Simulation"):
        st.session_state.stage = "welcome"
        st.session_state.score = 0
        st.session_state.ppdt_seen = False
        st.rerun()


