import time
import random

def ssb_game():
    print("==========================================")
    print("   WELCOME TO THE SSB CADET SIMULATOR     ")
    print("==========================================")
    name = input("Enter your name, Cadet: ")
    print(f"\nJai Hind, Cadet {name}! Your 5-day SSB journey begins now.\n")
    time.sleep(1.5)

    score = 0

    # --- STAGE 1: OIR (Officer Intelligence Rating) ---
    print("--- STAGE 1: OIR TEST (Logical Reasoning) ---")
    print("Solve these quick puzzles to clear Screening.\n")
    time.sleep(1)

    # Question 1
    print("Q1: Find the missing number in the series: 2, 6, 12, 20, 30, ?")
    ans1 = input("Your Answer: ").strip()
    if ans1 == "42":
        print("Correct! (+10 points)\n")
        score += 10
    else:
        print("Incorrect. The pattern is +4, +6, +8, +10, +12. Answer: 42.\n")

    # Question 2
    print("Q2: If NORTH is coded as SOUTH, and EAST is coded as WEST, where does the sun rise?")
    ans2 = input("Your Answer: ").strip().lower()
    if ans2 == "west":
        print("Sharp mind! Since East is coded as West, the sun rises in the West. (+10 points)\n")
        score += 10
    else:
        print("Tricky one! In this code, East = West. Answer: West.\n")

    # --- STAGE 2: SRT (Situation Reaction Test) ---
    print("--- STAGE 2: SITUATION REACTION TEST (SRT) ---")
    print("Choose the most practical, officer-like action.\n")
    time.sleep(1)

    print("Situation: You are going to school for your final exam, and you see an elderly man fall off his bicycle on an empty road.")
    print("1. Ignore him because your exam is more important.")
    print("2. Stop, help him up, give him water, call his family/ambulance, and then rush to your exam.")
    print("3. Stay with him the whole day and skip your exam.")
    
    ans3 = input("Enter 1, 2, or 3: ").strip()
    if ans3 == "2":
        print("Excellent! An officer balances social responsibility with personal duty. (+15 points)\n")
        score += 15
    elif ans3 == "3":
        print("Good heart, but leaving him in safe hands so you don't miss your exam is smarter. (+5 points)\n")
        score += 5
    else:
        print("An officer never ignores someone in need. (0 points)\n")

    # --- STAGE 3: PPDT (Observation Test) ---
    print("--- STAGE 3: PPDT MEMORY CHALLENGE ---")
    print("A scenario will flash on your screen for 4 seconds. Remember the details!\n")
    time.sleep(2)

    scenario = "SCENE: 3 students, 1 broken bridge, heavy rain, a school bag floating in the river."
    print("************************************************************")
    print(scenario)
    print("************************************************************")
    time.sleep(4)

    # Clear the screen by printing blank lines
    print("\n" * 40)

    print("Time's up! Answer these two questions about the picture:")
    q_students = input("1. How many students were in the scene? ").strip()
    q_weather = input("2. What was the weather like? (e.g., sunny, rainy, snowy): ").strip().lower()

    if q_students == "3":
        score += 10
    if "rain" in q_weather:
        score += 10

    print("\nCalculating your SSB Board Results...")
    time.sleep(2)

    # --- FINAL RESULT ---
    print("\n==========================================")
    print(f"FINAL SCORECARD FOR CADET {name.upper()}")
    print(f"Total Score: {score} / 55")
    print("==========================================")

    if score >= 40:
        print("RESULT: RECOMMENDED! Congratulations, you have the Officer Like Qualities (OLQs)!")
    elif score >= 25:
        print("RESULT: CONFERENCE OUT. You were very close! Practice your reasoning and observation.")
    else:
        print("RESULT: SCREENED OUT. Keep practicing and try again, Cadet!")

# Run the game
ssb_game()

