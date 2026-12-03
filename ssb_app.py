import time
import random

def ssb_game():
    print("=====================================================")
    print("      WELCOME TO THE SSB FULL-LENGTH SIMULATOR       ")
    print("=====================================================")
    name = input("Enter your name, Cadet: ").strip()
    if not name:
        name = "Cadet"
    print(f"\nJai Hind, Cadet {name}! Your 5-Stage SSB Assessment begins now.")
    print("Answer carefully. Every stage tests your Officer Like Qualities (OLQs).\n")
    time.sleep(2)

    score = 0

    # =====================================================
    # STAGE 1: OIR TEST (8 Logical & Numerical Puzzles)
    # =====================================================
    print("=====================================================")
    print("STAGE 1: OIR TEST (Officer Intelligence Rating)")
    print("Solve 8 tough reasoning puzzles (10 points each).")
    print("=====================================================\n")
    time.sleep(1.5)

    oir_bank = [
        {
            "q": "Find the missing number in the series: 2, 6, 12, 20, 30, ?",
            "ans": ["42"],
            "hint": "Pattern is +4, +6, +8, +10, +12 -> 42"
        },
        {
            "q": "If NORTH is coded as SOUTH, and EAST is coded as WEST, where does the sun rise?",
            "ans": ["west"],
            "hint": "East is coded as West."
        },
        {
            "q": "Complete the series: 3, 7, 15, 31, 63, ?",
            "ans": ["127"],
            "hint": "Double and add 1 each time -> 127"
        },
        {
            "q": "If 5 cadets can dig 5 trenches in 5 days, how many days will 1 cadet take to dig 1 trench?",
            "ans": ["5", "5 days"],
            "hint": "Each cadet works at a rate of 1 trench per 5 days."
        },
        {
            "q": "In a row of 40 cadets, Rohan is 11th from the left. What is his position number from the right?",
            "ans": ["30", "30th"],
            "hint": "40 - 11 + 1 = 30"
        },
        {
            "q": "Find the odd number out: 27, 64, 125, 144, 216",
            "ans": ["144"],
            "hint": "144 is a square (12^2), all others are cubes."
        },
        {
            "q": "A walks 10m North, turns right and walks 10m, turns right again and walks 10m. Which direction is he facing now?",
            "ans": ["south"],
            "hint": "North -> East -> South"
        },
        {
            "q": "Complete the letter series: Z, X, U, Q, L, ?",
            "ans": ["f"],
            "hint": "Gaps increase: -2, -3, -4, -5, -6 -> F"
        },
        {
            "q": "A father is 3 times as old as his son. After 12 years, he will be twice as old. What is the son's present age?",
            "ans": ["12", "12 years"],
            "hint": "3x + 12 = 2(x + 12) -> x = 12"
        },
        {
            "q": "Which rank does NOT belong with the others: Major, Captain, Colonel, Admiral?",
            "ans": ["admiral"],
            "hint": "Admiral is a Navy rank; the others are Army ranks."
        }
    ]

    selected_oir = random.sample(oir_bank, 8)
    for idx, item in enumerate(selected_oir, 1):
        print(f"Q{idx}: {item['q']}")
        user_ans = input("Your Answer: ").strip().lower()
        if user_ans in item["ans"]:
            print("Correct! (+10 points)\n")
            score += 10
        else:
            print(f"Incorrect. ({item['hint']})\n")
        time.sleep(0.5)

    # =====================================================
    # STAGE 2: SRT (6 Situation Reaction Tests)
    # =====================================================
    print("=====================================================")
    print("STAGE 2: SITUATION REACTION TEST (SRT)")
    print("Choose the most practical, officer-like action (15 points each).")
    print("=====================================================\n")
    time.sleep(1.5)

    srt_bank = [
        {
            "sit": "You are going to school for your final exam, and you see an elderly man fall off his bicycle on an empty road.",
            "opts": [
                "1. Ignore him because your exam is more important.",
                "2. Stop, help him up, give him water, call his family/ambulance, and rush to your exam.",
                "3. Stay with him the whole day and skip your exam."
            ],
            "best": "2",
            "mid": "3"
        },
        {
            "sit": "While leading a school trekking group, sudden heavy fog blocks the trail and two juniors panic.",
            "opts": [
                "1. Scold them for being weak and keep walking fast.",
                "2. Halt at a safe spot, calm everyone down, check compass/map, and move together slowly.",
                "3. Leave the group behind to go find help alone."
            ],
            "best": "2",
            "mid": "3"
        },
        {
            "sit": "You notice smoke coming out of a locked classroom during lunch break.",
            "opts": [
                "1. Run away from the school building immediately.",
                "2. Record a video on your phone to show your friends.",
                "3. Raise an alarm, alert teachers/staff, cut off the main power switch, and use a fire extinguisher."
            ],
            "best": "3",
            "mid": "1"
        },
        {
            "sit": "You are captain of your football team. 10 minutes before the final match, your star goalkeeper twists his ankle.",
            "opts": [
                "1. Forfeit the match since you cannot win without him.",
                "2. Arrange first-aid for him, put the reserve keeper in goal, motivate the team, and play smart.",
                "3. Force the injured goalkeeper to play anyway."
            ],
            "best": "2",
            "mid": "1"
        },
        {
            "sit": "While travelling by train to your SSB center, your wallet with ticket and money is stolen.",
            "opts": [
                "1. Get off at the next station and return home.",
                "2. Hide in the washroom until your station arrives.",
                "3. Inform the TTE and Railway Police immediately, show your call-up letter/ID, and call family."
            ],
            "best": "3",
            "mid": "1"
        },
        {
            "sit": "You accidentally break an expensive science lab microscope after class when nobody is watching.",
            "opts": [
                "1. Hide it inside the cupboard and leave quietly.",
                "2. Report the accident honestly to the teacher and offer to help repair or replace the part.",
                "3. Blame it on the previous batch of students."
            ],
            "best": "2",
            "mid": "1"
        },
        {
            "sit": "During a group discussion, two candidates start shouting aggressively at each other.",
            "opts": [
                "1. Shout even louder than them to make your point.",
                "2. Stay completely silent the whole time.",
                "3. Wait for a pause, intervene politely with facts, and invite quiet members to speak."
            ],
            "best": "3",
            "mid": "2"
        }
    ]

    selected_srt = random.sample(srt_bank, 6)
    for idx, item in enumerate(selected_srt, 1):
        print(f"Situation {idx}: {item['sit']}")
        for opt in item["opts"]:
            print(opt)
        ans = input("Enter 1, 2, or 3: ").strip()
        if ans == item["best"]:
            print("Officer-like decision! (+15 points)\n")
            score += 15
        elif ans == item["mid"]:
            print("Acceptable, though a more balanced approach exists. (+5 points)\n")
            score += 5
        else:
            print("Not a practical officer response. (0 points)\n")
        time.sleep(0.5)

    # =====================================================
    # STAGE 3: DOUBLE PPDT (Timed Memory Challenge)
    # =====================================================
    print("=====================================================")
    print("STAGE 3: DOUBLE PPDT OBSERVATION CHALLENGE")
    print("Two scenes will flash for 5 seconds each. Memorize details!")
    print("=====================================================\n")
    time.sleep(2)

    ppdt_bank = [
        {
            "scene": "SCENE: 3 students, 1 broken wooden bridge, heavy rain, and a RED school bag floating in the river.",
            "q1": "How many students were in the scene? ",
            "a1": "3",
            "q2": "What color was the school bag? ",
            "a2": "red"
        },
        {
            "scene": "SCENE: 4 villagers carrying 2 injured hikers on a BAMBOO stretcher near a mountain temple at sunset.",
            "q1": "How many villagers were carrying the stretcher? ",
            "a1": "4",
            "q2": "What material was the stretcher made of? ",
            "a2": "bamboo"
        },
        {
            "scene": "SCENE: 2 cadets repairing a punctured jeep tire on a DESERT highway while 1 officer checks a map.",
            "q1": "How many cadets were repairing the tire? ",
            "a1": "2",
            "q2": "Where was the jeep stranded? (forest/desert/snow): ",
            "a2": "desert"
        },
        {
            "scene": "SCENE: 5 NCC cadets planting 12 saplings along a railway track while a station master waves a GREEN flag.",
            "q1": "How many saplings were being planted? ",
            "a1": "12",
            "q2": "What color flag was the station master waving? ",
            "a2": "green"
        }
    ]

    selected_ppdt = random.sample(ppdt_bank, 2)
    for idx, p in enumerate(selected_ppdt, 1):
        input(f"Press ENTER when ready to view Picture {idx} for 5 seconds...")
        print("\n************************************************************")
        print(p["scene"])
Picture {idx} for 5 seconds...")
        print("\n************************************************************")
        print(p["scene"])
