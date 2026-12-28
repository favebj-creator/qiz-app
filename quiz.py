
import json
from pathlib import Path
file_path = Path(__file__).parent / "questions.json"

with open(file_path) as f:
    data = json.load(f)

questions = data["questions"]

def is_correct(answer, correct_answer):
    return answer.lower().strip() == correct_answer.lower().strip()

def quiz(question):
    answer = input(question)
    while answer.lower().strip() == "":
        print("Please type something")
        answer = input(question)
        print(f"You answered: {answer}!")
    return answer


score = 0

for item in questions:
    answer = quiz(item["question"])
    if is_correct(answer, item["answer"]):
        score += 1
print("\n======== Answers ========\n")
print(f"Your score is {score} out of {len(questions)}. Thank you for playing this quiz!")
for item in questions:
    print(f"The correct answer is: {item['answer']}")

from pathlib import Path

scores_file_path = Path(__file__).parent / "scores.txt"
name = input("What is your name ?")

with open(scores_file_path, "a") as f:
    f.write(f"{name}: {score}\n") 
print("Score saved!")
