import streamlit as st
import time
import random

# --- PAGE SETUP ---
st.set_page_config(page_title="SSB Full-Length Simulator(SSAP)", page_icon="🎖️", layout="centered")

# --- MASSIVE QUESTION BANKS (40+ ITEMS) ---
OIR_BANK = [
    {"q": "Find the missing number: 2, 6, 12, 20, 30, ?", "options": ["36", "40", "42", "44"], "ans": "42"},
    {"q": "If NORTH is coded as SOUTH, and EAST is coded as WEST, where does the sun rise?", "options": ["North", "South", "East", "West"], "ans": "West"},
    {"q": "Pointing to a photo, a man said, 'I have no brother or sister, but that man's father is my father's son.' Whose photo is it?", "options": ["His own", "His son's", "His father's", "His nephew's"], "ans": "His son's"},
    {"q": "Which rank does NOT belong with the others?", "options": ["Major", "Captain", "Colonel", "Admiral"], "ans": "Admiral"},
    {"q": "A clock shows 3:15. What is the exact angle between the hour and minute hands?", "options": ["0 degrees", "7.5 degrees", "15 degrees", "30 degrees"], "ans": "7.5 degrees"},
    {"q": "Complete the series: 3, 7, 15, 31, 63, ?", "options": ["95", "115", "127", "131"], "ans": "127"},
    {"q": "If 'BRAVE' is coded as 'CSBWF', how is 'PILOT' coded?", "options": ["QJMPU", "QJMPT", "QILPU", "RKNQV"], "ans": "QJMPU"},
    {"q": "A walks 10m North, turns right and walks 10m, turns right again and walks 10m. Which direction is he facing now?", "options": ["North", "South", "East", "West"], "ans": "South"},
    {"q": "If 5 cadets can dig 5 trenches in 5 days, how many days will 1 cadet take to dig 1 trench?", "options": ["1 day", "2.5 days", "5 days", "25 days"], "ans": "5 days"},
    {"q": "Find the odd one out: 27, 64, 125, 144, 216", "options": ["27", "64", "144", "216"], "ans": "144"},
    {"q": "In a row of 40 cadets, Rohan is 11th from the left. What is his position from the right?", "options": ["29th", "30th", "31st", "28th"], "ans": "30th"},
    {"q": "If 'Water' is called 'Food', 'Food' is called 'Tree', 'Tree' is called 'Sky', where do fruits grow?", "options": ["Food", "Tree", "Sky", "Water"], "ans": "Sky"},
    {"q": "Complete the letter series: Z, X, U, Q, L, ?", "options": ["F", "G", "H", "E"], "ans": "F"},
    {"q": "A father is 3 times as old as his son. After 12 years, he will be twice as old. What is the son's present age?", "options": ["10", "12", "14", "16"], "ans": "12"},
    {"q": "Which number replaces the question mark: 4, 9, 25, 49, 121, ?", "options": ["144", "169", "196", "225"], "ans": "169"}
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
    },
    {
        "situation": "You are the captain of your school football team. Just 10 minutes before the final match, your star goalkeeper twists his ankle. What do you do?",
        "options": [
            "Forfeit the match since you cannot win without him.",
            "Arrange first-aid for him, put the reserve keeper in goal, motivate the team, and play defensively.",
            "Force the injured goalkeeper to play anyway."
        ],
        "best": "Arrange first-aid for him, put the reserve keeper in goal, motivate the team, and play defensively.",
        "mid": "Forfeit the match since you cannot win without him."
    },
    {
        "situation": "While travelling on a train, you realize your wallet containing your ticket and money has been stolen. You still have 4 hours left to reach your SSB center.",
        "options": [
            "Get off at the next station and return home.",
            "Inform the TTE and Railway Police immediately, show your call-up letter/ID, and borrow a phone to inform family.",
            "Hide in the washroom until your station arrives."
        ],
        "best": "Inform the TTE and Railway Police immediately, show your call-up letter/ID, and borrow a phone to inform family.",
        "mid": "Get off at the next station and return home."
    },
    {
        "situation": "During a group discussion in SSB, two candidates start shouting aggressively at each other and nobody else gets a chance to speak.",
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
            "Tell them nothing can be done until power returns.",
            "Collect ice from nearby shops/houses in an insulated flask and coordinate with local volunteers for medical help.",
            "Wait for government rescue boats to arrive the next day."
        ],
        "best": "Collect ice from nearby shops/houses in an insulated flask and coordinate with local volunteers for medical help.",
        "mid": "Wait for government rescue boats to arrive the next day."
    }
]

PPDT_BANK = [
    {
        "scene": "📸 **SCENE 1:** 3 students, 1 broken wooden bridge, heavy rain, and a red school bag floating in the river.",
        "q1": "How many students were in the scene?",
        "ans1": 3,
        "q2": "What color was the school bag?",
        "ans2": "red"
    },
    {
        "scene": "📸 **SCENE 2:** 4 villagers carrying 2 injured hikers on a bamboo stretcher near a mountain temple at sunset.",
        "q1": "How many villagers were carrying the stretcher?",
        "ans1": 4,
        "q2": "What was the stretcher made of?",
        "ans2": "bamboo"
    },
    {
        "scene": "📸 **SCENE 3:** 2 cadets repairing a punctured jeep tire on a desert highway while 1 officer checks a map.",
        "q1": "How many cadets were repairing the tire?",
        "ans1": 2,
        "q2": "Where was the jeep stranded? (e.g., forest, desert, snow)",
        "ans2": "desert"
    },
    {
        "scene": "📸 **SCENE 4:** 5 NCC cadets planting 12 saplings along a railway track while a station master watches with a green flag.",
        "q1": "How many saplings were being planted?",
        "ans1": 12,
