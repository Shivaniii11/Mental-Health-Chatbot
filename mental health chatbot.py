import random
import json
from datetime import datetime
import os
import hashlib

USERS_FILE = "users.json"

# ---------------- LOAD / SAVE USERS ----------------
def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

# ---------------- PASSWORD HASH ----------------
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ---------------- REGISTER ----------------
def register():
    users = load_users()

    username = input("Choose username: ")
    if username in users:
        print("❌ Username already exists")
        return

    password = input("Choose password: ")

    users[username] = {
        "password": hash_password(password),
        "history": [],
        "moods": []
    }

    save_users(users)
    print("✅ Registration successful!")

# ---------------- LOGIN ----------------
def login():
    users = load_users()

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username]["password"] == hash_password(password):
        print("✅ Login successful!")
        return username, users
    else:
        print("❌ Invalid credentials")
        return None, None

# ---------------- RESPONSES ----------------
responses = {
    "sad": [
        "I'm really sorry you're feeling this way 💙",
        "It’s okay to feel sad sometimes.",
        "Would you like to share more?"
    ],
    "anxious": [
        "Take a deep breath. You are safe.",
        "Try breathing slowly.",
        "You’ve handled tough times before."
    ],
    "happy": [
        "That’s amazing 😊",
        "Glad you're feeling good!",
        "Keep enjoying the moment!"
    ],
    "angry": [
        "I understand anger can be intense.",
        "Let’s calm down together.",
        "Try taking a short break."
    ],
    "lonely": [
        "You’re not alone 💙",
        "I'm here for you.",
        "Want to talk more?"
    ],
    "default": [
        "I'm listening.",
        "Tell me more.",
        "That sounds important."
    ]
}

# ---------------- KEYWORDS ----------------
emotion_keywords = {
    "sad": ["sad", "depressed", "cry", "down"],
    "anxious": ["stress", "anxious", "worried", "panic"],
    "happy": ["happy", "good", "great"],
    "angry": ["angry", "mad", "frustrated"],
    "lonely": ["alone", "lonely"]
}

# ---------------- EMERGENCY ----------------
emergency_words = ["suicide", "kill myself", "end my life"]

# ---------------- DETECT EMOTION ----------------
def detect_emotion(text):
    text = text.lower()

    for word in emergency_words:
        if word in text:
            return "emergency"

    for emotion, keywords in emotion_keywords.items():
        for word in keywords:
            if word in text:
                return emotion

    return "default"

# ---------------- SUGGESTIONS ----------------
def suggestion(emotion):
    tips = {
        "sad": "Write your feelings in a journal.",
        "anxious": "Try 4-7-8 breathing.",
        "angry": "Take a short walk.",
        "lonely": "Call someone you trust.",
        "happy": "Keep doing what you love!"
    }
    return tips.get(emotion, "")

# ---------------- EXERCISES ----------------
def breathing_exercise():
    print("\n🧘 Inhale (4) → Hold (4) → Exhale (6)\n")

def grounding_exercise():
    print("\n🌱 5 things you see, 4 feel, 3 hear, 2 smell, 1 taste\n")

# ---------------- CHAT ----------------
def chat(users, username):
    print("\n💬 Chat started (type 'exit' to stop)\n")

    while True:
        text = input("You: ")

        if text.lower() == "exit":
            break

        emotion = detect_emotion(text)

        if emotion == "emergency":
            print("\n🚨 IMPORTANT:")
            print("Please contact someone immediately.")
            print("India Helpline: 9152987821\n")
            continue

        reply = random.choice(responses[emotion])
        tip = suggestion(emotion)

        print("Bot:", reply)
        if tip:
            print("💡 Tip:", tip)

        users[username]["history"].append({
            "time": str(datetime.now()),
            "text": text,
            "emotion": emotion
        })

        save_users(users)

# ---------------- ADVANCED MOOD TRACKER ----------------
def mood_tracker(users, username):
    valid_moods = ["happy", "sad", "anxious", "angry", "lonely"]

    mood = input("Enter mood (happy/sad/anxious/angry/lonely): ").lower()

    if mood not in valid_moods:
        print("❌ Invalid mood")
        return

    level = input("Intensity (1-5): ")
    if not level.isdigit() or not (1 <= int(level) <= 5):
        print("❌ Enter number between 1-5")
        return

    emojis = {
        "happy": "😊",
        "sad": "😢",
        "anxious": "😰",
        "angry": "😠",
        "lonely": "💙"
    }

    users[username]["moods"].append({
        "date": str(datetime.now().date()),
        "mood": mood,
        "intensity": int(level)
    })

    save_users(users)

    print(f"{emojis[mood]} Mood saved!")
    print("💡 Tip:", suggestion(mood))

# ---------------- HISTORY ----------------
def view_history(users, username):
    print("\n📜 Last 5 Chats:")
    for h in users[username]["history"][-5:]:
        print(h["time"], "|", h["emotion"], "|", h["text"])

# ---------------- SUMMARY ----------------
def summary(users, username):
    print("\n📊 Mood Summary:")

    count = {}
    for h in users[username]["history"]:
        e = h["emotion"]
        count[e] = count.get(e, 0) + 1

    for k, v in count.items():
        print(f"{k}: {v}")

# ---------------- MAIN ----------------
def main():
    print("🧠 Mental Health Chatbot")

    while True:
        print("\n1 Register\n2 Login\n3 Exit")
        choice = input("Choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            username, users = login()

            if username:
                print(f"\nWelcome {username} 💙")

                while True:
                    print("\n--- MENU ---")
                    print("1 Chat")
                    print("2 Mood Tracker")
                    print("3 View History")
                    print("4 Exercises")
                    print("5 Summary")
                    print("6 Logout")

                    ch = input("Choice: ")

                    if ch == "1":
                        chat(users, username)

                    elif ch == "2":
                        mood_tracker(users, username)

                    elif ch == "3":
                        view_history(users, username)

                    elif ch == "4":
                        print("\n1 Breathing\n2 Grounding")
                        ex = input("Choice: ")
                        if ex == "1":
                            breathing_exercise()
                        else:
                            grounding_exercise()

                    elif ch == "5":
                        summary(users, username)

                    elif ch == "6":
                        print("👋 Logged out")
                        break

        elif choice == "3":
            print("Take care 💙")
            break

# ---------------- RUN ----------------
if __name__ == "__main__":
    main()