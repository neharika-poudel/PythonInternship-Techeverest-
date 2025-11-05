# Simple Quiz App
questions = {
    "Where is Neha's home?": "kathmandu",
    "Which body part is used for senses?": "skin",
    "Which language is used for web development?": "python",
    "What is 5 + 7?": "12",
    "Who created Python?": "guido van rossum"
}

score = 0
print(" Welcome to Quiz!\n")

for q, ans in questions.items():
    my_ans = input(q + " ").lower()
    if my_ans  == ans:
        print(" right!\n")
        score += 1
    else:
        print(f" No it is not right! The correct answer is {ans}.\n")

print(f"Your total score: {score}/{len(questions)}")

