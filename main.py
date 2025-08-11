import json
from datetime import datetime

def save_results(score, total_questions):
    result_data = {
        "score": score,
        "total_questions": total_questions,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    try:
        with open("results.txt", "a") as f:
            f.write(json.dumps(result_data) + "\\n")
    except Exception as e:
        print(f"Error saving results: {e}")

def run_quiz():
    questions = {
        "What is the capital of France?": {
            "options": ["A. Paris", "B. London", "C. Berlin", "D. Madrid"],
            "answer": "A"
        },
        "Which planet is known as the Red Planet?": {
            "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Venus"],
            "answer": "B"
        },
        "What is the largest ocean on Earth?": {
            "options": ["A. Atlantic", "B. Indian", "C. Arctic", "D. Pacific"],
            "answer": "D"
        },
        "Who wrote 'Romeo and Juliet'?": {
            "options": ["A. Charles Dickens", "B. William Shakespeare", "C. Mark Twain", "D. Jane Austen"],
            "answer": "B"
        },
        "What is the chemical symbol for water?": {
            "options": ["A. H2O", "B. CO2", "C. O2", "D. NaCl"],
            "answer": "A"
        }
    }

    score = 0
    total_questions = len(questions)

    print("Welcome to the Quiz Application!")
    print("Please select the correct option (A, B, C, or D) for each question.\n")

    for question, data in questions.items():
        print(question)
        for option in data["options"]:
            print(option)
        
        while True:
            user_answer = input("Your answer: ").strip().upper()
            if user_answer in ['A', 'B', 'C', 'D']:
                break
            else:
                print("You can only choose from the letters that are option for the answer")
        
        if user_answer == data["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Incorrect! The correct answer is {data['answer']}.\n")

    percentage = round((score / total_questions) * 100)
    print(f"Quiz completed! Your final score is {score} out of {total_questions}.")
    print(f"Percentage: {percentage}%")

    # Performance feedback based on percentage
    if percentage >= 80:
        print("Excellent performance! ")
    elif percentage >= 60:
        print("Good job! ")
    else:
        print("Keep practicing! ")

    save_results(score, total_questions)
    print("Your results have been saved to results.txt.")

if __name__ == "__main__":
    run_quiz()
