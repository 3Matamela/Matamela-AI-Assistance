
# ==================================
# JARVIS AI ASSISTANT
# Version 2.0
# Wanani & Mudodzwa Digitals
# ==================================

import datetime


def start_jarvis():

    print("=" * 45)
    print("          JARVIS AI ASSISTANT")
    print("             Version 2.0")
    print("=" * 45)

    name = input("\nWhat should I call you? ")

    print(f"\nWelcome back, {name}.")
    print("JARVIS is online. How can I assist you?")

    while True:

        command = input("\nYou: ").strip().lower()

        if command in ["exit", "quit", "shutdown"]:
            print("JARVIS: Shutting down. Goodbye!")
            break

        elif any(word in command for word in ["time", "clock"]):
            current_time = datetime.datetime.now()
            print("JARVIS:", current_time.strftime("The time is %H:%M:%S"))

        elif any(word in command for word in ["date", "day"]):
            today = datetime.date.today()
            print("JARVIS: Today's date is", today)

        elif any(word in command for word in [
            "hello", "hi", "hey",
            "good morning", "good afternoon", "good evening"
        ]):
            print("JARVIS: Hello! It is good to hear from you.")

        elif "how are you" in command:
            print("JARVIS: All systems are running smoothly!")

        elif "who are you" in command:
            print("JARVIS: I am JARVIS, your personal AI assistant.")

        elif command in ["help", "commands"]:
            print("""
JARVIS COMMANDS:

1. Greetings
2. Time
3. Date
4. How are you?
5. Who are you?
6. Exit
""")

        else:
            print("JARVIS: I don't understand that yet.")

start_jarvis()
