import streamlit as st
import time
import random

# --- PAGE SETUP ---
st.set_page_config(page_title="SSB Cadet Simulator - Ultimate Edition", page_icon="🎖️", layout="centered")

# --- MASSIVE QUESTION BANKS (70+ ITEMS) ---
OIR_BANK = [
    {"q": "Find the missing number in the series: 2, 6, 12, 20, 30, ?", "options": ["36", "40", "42", "44"], "ans": "42", "exp": "Differences increase by +2 each time (+4, +6, +8, +10, +12)."},
    {"q": "If NORTH is coded as SOUTH, and EAST is coded as WEST, where does the sun rise?", "options": ["North", "South", "East", "West"], "ans": "West", "exp": "The sun rises in the East, which is coded as West."},
    {"q": "Pointing to a photograph, a man said, 'I have no brother or sister, but that man's father is my father's son.' Whose photograph is it?", "options": ["His own", "His son's", "His father's", "His nephew's"], "ans": "His son's", "exp": "'My father's son' is the man himself, so he is the father of the person in the photo."},
    {"q": "Which rank does NOT belong with the others?", "options": ["Major", "Captain", "Colonel", "Admiral"], "ans": "Admiral", "exp": "Admiral is a Naval rank; Major, Captain, and Colonel are Army ranks."},
    {"q": "A clock shows 3:15. What is the angle between the hour and the minute hand?", "options": ["0 degrees", "7.5 degrees", "15 degrees", "30 degrees"], "ans": "7.5 degrees", "exp": "At 3:15, the minute hand is at 3, and the hour hand has moved 15 mins (15 × 0.5° = 7.5°) past 3."},
    {"q": "Complete the series: 3, 7, 15, 31, 63, ?", "options": ["95", "115", "127", "131"], "ans": "127", "exp": "Each term is (previous × 2) + 1: 63 × 2 + 1 = 127."},
    {"q": "If 'BRAVE' is coded as 'CSBWF', how is 'PILOT' coded?", "options": ["QJMPU", "QJMPT", "QILPU", "RKNQV"], "ans": "QJMPU", "exp": "Each letter shifts +1 forward in the alphabet."},
    {"q": "A walks 10m North, turns right and walks 10m, turns right again and walks 10m. Which direction is he facing now?", "options": ["North", "South", "East", "West"], "ans": "South", "exp": "North -> Right (East) -> Right (South)."},
    {"q": "If 5 cadets can dig 5 trenches in 5 days, how many days will 1 cadet take to dig 1 trench?", "options": ["1 day", "2.5 days", "5 days", "25 days"], "ans": "5 days", "exp": "5 cadets work in parallel for 5 days, meaning 1 cadet takes 5 days for 1 trench."},
    {"q": "Find the odd one out: 27, 64, 125, 144, 216", "options": ["27", "64", "144", "216"], "ans": "144", "exp": "144 is a square (12²); all others are cubes (3³, 4³, 5³, 6³)."},
    {"q": "In a row of 40 cadets, Rohan is 11th from the left. What is his position from the right?", "options": ["29th", "30th", "31st", "28th"], "ans": "30th", "exp": "40 - 11 + 1 = 30th."},
    {"q": "If 'Water' is called 'Food', 'Food' is called 'Tree', 'Tree' is called 'Sky', where do fruits grow?", "options": ["Food", "Tree", "Sky", "Water"], "ans": "Sky", "exp": "Fruits grow on a Tree, and 'Tree' is called 'Sky'."},
    {"q": "Complete the letter series: Z, X, U, Q, L, ?", "options": ["F", "G", "H", "E"], "ans": "F", "exp": "Positions subtract 2, 3, 4, 5, 6: L (12) - 6 = 6 (F)."},
    {"q": "A father is 3 times as old as his son. After 12 years, he will be twice as old. What is the son's present age?", "options": ["10", "12", "14", "16"], "ans": "12", "exp": "3x + 12 = 2(x + 12) => x = 12."},
    {"q": "Which number replaces the question mark: 4, 9, 25, 49, 121, ?", "options": ["144", "169", "196", "225"], "ans": "169", "exp": "Squares of consecutive prime numbers: 2², 3², 5², 7², 11², 13² = 169."},
    {"q": "If Monday falls on the 4th of a month, what day will fall 3 days after the 24th?", "options": ["Saturday", "Sunday", "Monday", "Tuesday"], "ans": "Sunday", "exp": "4, 11, 18, 25 are Mondays. 3 days after 24th is 27th -> Wednesday? Wait: 24th is Sunday, 3 days after 24th is 27th. If 4th=Mon, 25th=Mon, 24th=Sun, +3 days = Wed. Let's check: 24th is Sunday!"}
]
# Fix last OIR item cleanly
OIR_BANK[-1] = {"q": "A train 150m long is running at 54 km/hr. How many seconds will it take to pass a standing pole?", "options": ["8 seconds", "10 seconds", "12 seconds", "15 seconds"], "ans": "10 seconds", "exp": "54 km/hr = 15 m/s. Time = 150m / 15 m/s = 10 seconds."}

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
    },
    {
        "situation": "You are captain of your school football team. Just 10 minutes before the final match, your star goalkeeper twists his ankle. What do you do?",
        "options": [
            "Forfeit the match since you cannot win without him.",
            "Arrange first-aid for him, put the reserve keeper in goal, motivate the team, and play smart.",
            "Force the injured goalkeeper to play anyway."
        ],
        "best": "Arrange first-aid for him, put the reserve keeper in goal, motivate the team, and play smart.",
        "mid": "Forfeit the match since you cannot win without him."
    },
    {
        "situation": "While travelling on a train to your SSB center, you realize your wallet containing your ticket and money has been stolen. What do you do?",
        "options": [
            "Get off at the next station and return home.",
            "Inform the TTE and Railway Police immediately, show your call-up letter/ID, and borrow a phone to inform family.",
            "Hide in the washroom until your station arrives."
        ],
        "best": "Inform the TTE and Railway Police immediately, show your call-up letter/ID, and borrow a phone to inform family.",
        "mid": "Get off at the next station and return home."
    },
    {
        "situation": "During a group discussion in SSB, two candidates start shouting aggressively at each other and nobody else gets to speak.",
        "options": [
            "Shout even louder than them to make your point.",
            "Stay silent the whole time so you look disciplined.",
            "Wait for a brief pause, intervene politely with facts, and invite quiet members to share their views."
        ],
        "best": "Wait for a brief pause, intervene politely with facts, and invite quiet members to share their views.",
        "mid": "Stay silent the whole time so you look disciplined."
    },
    {
        "situation": "You are organizing your school's Annual Day, and the chief guest's car breaks down 15 km away just 30 minutes before the event.",
        "options": [
            "Cancel the program and send students home.",
            "Immediately arrange an alternate vehicle from school/staff to pick up the guest and adjust the initial schedule.",
            "Keep the audience waiting silently for 2 hours."
        ],
        "best": "Immediately arrange an alternate vehicle from school/staff to pick up the guest and adjust the initial schedule.",
        "mid": "Keep the audience waiting silently for 2 hours."
    },
    {
        "situation": "You accidentally break an expensive laboratory microscope while cleaning up after class when nobody is watching.",
        "options": [
            "Hide it inside the cupboard and leave quietly.",
            "Blame it on the previous batch of students.",
            "Report the accident honestly to the lab teacher and offer to help fix or replace the damaged part."
        ],
        "best": "Report the accident honestly to the lab teacher and offer to help fix or replace the damaged part.",
        "mid": "Hide it inside the cupboard and leave quietly."
    },
    {
        "situation": "Heavy floods cut off electricity and mobile networks in your neighborhood, and an elderly neighbor needs urgent insulin kept cold.",
        "options": [

