questions = {
    "Which language are we learning? ": "python",
    "What does CPU stand for? ": "central processing unit",
    "Which keyword creates a function? ": "def",
    "Which data type stores key-value pairs? ": "dictionary",
    "Which symbol starts a comment? ": "#"
}

score = 0

for question, answer in questions.items():
    user_answer = input(question).strip().lower()

    if user_answer == answer:
        print("Correct!")
        score += 1
    else:
        print("Incorrect! Answer:", answer)

print("\nQuiz Completed!")
print("Final Score:", score, "/", len(questions))
print("Percentage:", score / len(questions) * 100, "%")