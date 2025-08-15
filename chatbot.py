import random

def chatbot():
    print("🤖 ChatBot: Hello! I’m Jarvis. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").strip().lower()

        if user_input in ["bye", "exit", "quit"]:
            print("🤖 ChatBot: Goodbye! Have a great day!")
            break

        # Greetings
        elif any(word in user_input for word in ["hello", "hi", "hey"]):
            responses = [
                "Hi there! How can I help you?",
                "Hello! What’s on your mind?",
                "Hey! How are you doing today?"
            ]
            print("🤖 ChatBot:", random.choice(responses))

        # How are you
        elif "how are you" in user_input:
            responses = [
                "I’m doing great, thanks for asking! How about you?",
                "All systems running smoothly! How’s your day?",
                "Feeling awesome! What about you?"
            ]
            print("🤖 ChatBot:", random.choice(responses))

        # Name
        elif "your name" in user_input:
            print("🤖 ChatBot: My name is Jarvis.")

        # Help
        elif "help" in user_input:
            print("🤖 ChatBot: You can ask me about my name, the weather, time, jokes, programming tips, and more!")

        # Weather
        elif "weather" in user_input:
            print("🤖 ChatBot: I can’t check real-time weather, but I hope it’s sunny where you are!")

        # Time question
        elif "time" in user_input:
            from datetime import datetime
            now = datetime.now().strftime("%H:%M:%S")
            print(f"🤖 ChatBot: The current time is {now}.")

        # Date question
        elif "date" in user_input:
            from datetime import datetime
            today = datetime.now().strftime("%Y-%m-%d")
            print(f"🤖 ChatBot: Today’s date is {today}.")

        # Joke
        elif "joke" in user_input:
            jokes = [
                "Why did the programmer quit his job? Because he didn’t get arrays. 😂",
                "I told my computer I needed a break, and now it won’t stop sending me KitKat ads.",
                "Why do Java developers wear glasses? Because they don’t see sharp."
            ]
            print("🤖 ChatBot:", random.choice(jokes))

        # Programming tips
        elif "python tip" in user_input:
            tips = [
                "Use list comprehensions for cleaner loops.",
                "Always use virtual environments for Python projects.",
                "Use 'enumerate()' when you need index and value in a loop."
            ]
            print("🤖 ChatBot:", random.choice(tips))

        elif "programming" in user_input:
            print("🤖 ChatBot: Programming is fun! Practice daily and build projects to improve.")

        # Fallback
        else:
            print("🤖 ChatBot: Hmm, I’m not sure about that. Could you try asking differently?")

if __name__ == "__main__":
    chatbot()
