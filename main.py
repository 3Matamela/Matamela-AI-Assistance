
# ==================================
# JARVIS AI ASSISTANT
# Version 1.0
# Created by Wanani & Mudodzwa Digitals
# ==================================

import datetime

def start_jarvis():
    print("=" * 40)
    print("       JARVIS AI ASSISTANT")
    print("=" * 40)

    name = input("What should I call you? ")

    print(f"\nHello {name}. I am JARVIS.")
    print("Your personal assistant is now online.")

    while True:
        command = input("\nHow can I help you? ").lower()

        if command == "hello":
            print("Hello! How can I assist you?")

        elif command == "time":
            current_time = datetime.datetime.now()
            print("The current time is:", current_time.strftime("%H:%M:%S"))

        elif command == "date":
            today = datetime.date.today()
            print("Today's date is:", today)

        elif command == "help":
            print("Available commands:")
            print("- hello")
            print("- time")
            print("- date")
            print("- exit")

        elif command == "exit":
            print("Shutting down. Goodbye!")
            break

        else:
            print("I don't understand that command yet.")

start_jarvis()

