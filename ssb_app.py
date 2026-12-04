import streamlit as st
import time

# --- PAGE SETUP ---
st.set_page_config(page_title="SSB Cadet Simulator(Sainik school Ambikapur)", page_icon="🎖️", layout="centered")
# --- BRIGHT VISIBLE BACKGROUND PHOTO + GLASS CARD FOR READABILITY ---
bg_image = "data:image/webp;base64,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"

st.markdown(f"""
    <style>
    /* Bright, clear background photo with only a light 35% tint */
    .stApp {{
        background-image: linear-gradient(rgba(7, 19, 38, 0.30), rgba(13, 37, 76, 0.40)),
                          url("{bg_image}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    /* Translucent dark glass box behind questions so photo shines around it */
    .block-container {{
        background-color: rgba(7, 19, 38, 0.72);
        backdrop-filter: blur(6px);
        border-radius: 16px;
        padding: 2.2rem !important;
        margin-top: 2rem;
        margin-bottom: 2rem;
        border: 1px solid rgba(56, 189, 248, 0.35);
    }}

    /* Headings in Sky Blue & Silver */
    h1 {{
        color: #38bdf8 !important;
        text-shadow: 0px 0px 12px rgba(56, 189, 248, 0.6);
        font-family: 'Trebuchet MS', sans-serif;
    }}
    h2, h3 {{
        color: #e2e8f0 !important;
    }}

    /* IAF Squadron Buttons */
    .stButton > button {{
        background: linear-gradient(90deg, #0284c7 0%, #38bdf8 100%);
        color: #041024;
        font-weight: bold;
        border-radius: 8px;
        border: 2px solid #e2e8f0;
        padding: 0.55rem 1.3rem;
        transition: 0.3s;
    }}
    .stButton > button:hover {{
        background: linear-gradient(90deg, #e2e8f0 0%, #f8fafc 100%);
        color: #071326;
        transform: scale(1.03);
    }}

    /* Crisp White Text Visibility */
    .stRadio label, .stTextInput label, .stNumberInput label, p, li {{
        color: #ffffff !important;
        font-size: 1.05rem;
    }}
    </style>
""", unsafe_allow_html=True)

# Initialize memory (Session State) so Streamlit remembers your score and progress
if "stage" not in st.session_state:
    st.session_state.stage = "welcome"
if "score" not in st.session_state:
    st.session_state.score = 0
if "name" not in st.session_state:
    st.session_state.name = ""

# --- HEADER ---
st.title("🎖️ SSB PREPARATION FOR CADETS ")
st.markdown("Test your **Officer Like Qualities (OLQs)** across OIR, SRT, PPDT, and WAT!")
st.markdown("_________ESPACIALLY FOR SAINIK AND MILITARY SCHOOL CADETS_________  ")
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
    for i in range(1, 6):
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

    # Submit button appears once all 5 scenes are viewed
    if (st.session_state.ppdt_seen_1 and st.session_state.ppdt_seen_2 and 
        st.session_state.ppdt_seen_3 and st.session_state.ppdt_seen_4 and 
        st.session_state.ppdt_seen_5):
        
        if st.button("Submit All 10 Observations ➡️"):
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
            
            st.session_state.stage = "wat"
            st.rerun()
    else:
        st.warning("Flash all 5 scenes above to unlock the Submit button!")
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
# STAGE 5: FINAL SCORECARD (Updated for 450 pts)
# ==========================================
elif st.session_state.stage == "result":
    st.balloons()
    st.subheader(f"📋 Final Board Result: Cadet {st.session_state.name}")
    
    total = st.session_state.score
    # 100 (OIR) + 150 (SRT) + 100 (PPDT) + 100 (WAT) = 450
    st.metric(label="Total SSB Score", value=f"{total} / 450")

    if total >= 340:
        st.success("🎉 **RECOMMENDED!** You demonstrated strong Officer Like Qualities (OLQs) across all 40 questions! Chest Number 1!")
    elif total >= 225:
        st.warning("⚠️ **CONFERENCE OUT.** Very close! Brush up on your observation and quick reasoning.")
    else:
        st.error("❌ **SCREENED OUT.** Keep practicing daily and try again, Cadet!")

    if st.button("🔄 Restart Simulation"):
        st.session_state.stage = "welcome"
        st.session_state.score = 0
        for i in range(1, 6):
            st.session_state[f"ppdt_seen_{i}"] = False
        st.rerun()

# ==========================================
# STAGE 5: FINAL SCORECARD
#      !!!Sainik school Ambikapur!!!
# ==========================================
elif st.session_state.stage == "result":
    st.balloons()
    st.subheader(f"📋 Final Board Result: Cadet {st.session_state.name}")
    
    total = st.session_state.score
    st.metric(label="Total SSB Score", value=f"{total} / 450")

    if total >= 340:
        st.success("🎉 **RECOMMENDED!** You demonstrated strong Officer Like Qualities (OLQs) across all 40 questions. Chest Number 1!")
    elif total >= 225:
        st.warning("⚠️ **CONFERENCE OUT.** Very close! Brush up on your observation and quick reasoning.")
    else:
        st.error("❌ **SCREENED OUT.** Keep practicing daily and try again, Cadet!")

    if st.button("🔄 Restart Simulation"):
        st.session_state.stage = "welcome"
        st.session_state.score = 0
        st.session_state.ppdt_seen_1 = False
        st.session_state.ppdt_seen_2 = False
        st.session_state.ppdt_seen_3 = False
        st.session_state.ppdt_seen_4 = False
        st.session_state.ppdt_seen_5 = False
        st.rerun()


