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


