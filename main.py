# Study Buddy "agent" using plain Python functions

# Task 1: Introduce yourself
def introduce_yourself():
    return "Hi! I’m your friendly Study Buddy, here to help you stay focused and motivated."

# Task 2: Motivation reminder
def motivation_reminder():
    return "Keep going! Take a deep breath and focus on one task at a time."

# Task 3: Summarize text
def summarize_text(text):
    return f"Summary: {text[:50]}..."  # simple demo

# Task 4: Mini quiz
def mini_quiz():
    questions = {
        "What is the process by which plants make food?": "Photosynthesis",
        "What gas do plants release during photosynthesis?": "Oxygen"
    }
    for q, a in questions.items():
        print("Question:", q)
        print("Answer:", a)

# Run all tasks
print(introduce_yourself())
print(motivation_reminder())
print(summarize_text("Photosynthesis is the process by which plants make food using sunlight."))
mini_quiz()

# Task 5: Rewards / Fun feedback
def reward_feedback():
    return "🎉 Great job staying focused! Keep up the good work! 🎯"
# Reward / Fun feedback
def reward_feedback():
    return "🎉 Great job staying focused! Keep up the good work! 🎯"


import random

# --- Task 1: Introduce yourself ---
def introduce_yourself():
    return "Hi! I’m your friendly Study Buddy, here to help you stay focused and motivated."

# --- Task 2: Motivation reminder ---
def motivation_reminder():
    return "Keep going! Take a deep breath and focus on one task at a time."

# --- Task 3: Summarize text ---
def summarize_text(text):
    return f"Summary: {text[:50]}..."  # simple demo

# --- Task 4: Mini quiz ---
def mini_quiz():
    questions = {
        "What is the process by which plants make food?": "Photosynthesis",
        "What gas do plants release during photosynthesis?": "Oxygen"
    }
    for q, a in questions.items():
        print("\nQuestion:", q)
        print("Answer:", a)

# --- Task 5: Reward / Fun feedback ---
def reward_feedback():
    return "🎉 Great job staying focused! Keep up the good work! 🎯"

# --- Task 6: Break reminders ---
def break_reminder():
    suggestions = [
        "💧 Take a sip of water!",
        "🚶‍♂️ Stand up and walk around for a minute.",
        "🧘 Do a 1-minute stretch or breathing exercise.",
        "🏃‍♀️ Do 10 quick squats to refresh yourself.",
        "🍎 Have a healthy snack!"
    ]
    return random.choice(suggestions)

# --- Run all tasks ---
print(introduce_yourself())
print(motivation_reminder())
print(summarize_text("Photosynthesis is the process by which plants make food using sunlight."))
mini_quiz()
print(reward_feedback())
print("\nBreak suggestion:", break_reminder())
