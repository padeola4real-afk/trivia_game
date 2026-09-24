import os
import json
from random import  sample
from utils import get_input, show_feedback, validate_question


"""Orchestrate the game stages"""

def main():
    print("\n=======[TRIVIA-QUIZ]======\n")

    points_per_question = 5
    questions_per_round = 10
    total_score = questions_per_round * points_per_question

    subject_files = {
        "1": "english",
        "2": "maths",
        "3": "python",
        "4": "go",
        "5": "general"
    }

    while True:

        print("""
            Select Subject
            [1] English         [2] Maths
            [3] python          [4] Go
            [5] General Knowledge
        """)

       
        file_path = subject_files[get_input("Pick a Subject: ", ["1", "2", "3", "4", "5"])]
        questions = load_questions(file_path)
    
        if not questions:
            print("Choose Again")
            continue
   
        score = 0
        sample_question = sample(questions, min(questions_per_round, len(questions)))
     
         

        print("Choose the correct answer from the listed options [a], [b]....\n")
        
        for num, question in enumerate(sample_question):
            question_score = play_round(question, num + 1, points_per_question)
            score += question_score

        print(show_summary(score, total_score) + "\n")
        play_again = get_input("Do you want to play again? [y/n]: ", ["y", "n"])
        if play_again == "n":
            break

    print("SEE YOU SOON")

"""Runs a single question round; returns points earned."""

def play_round(question, ref_number, points_per_question):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    valid_options = list(alphabet[:len(question["options"])])

    modified_option = [f"{label} {opt}" for label, opt in zip(valid_options, question["options"])]
       
    print(f"""
            question {ref_number}. {question['question']}
            Answer choice: {', '.join(modified_option)}
            """)

    user_response = get_input("Enter Selected Answer: ", valid_options)
    input_conversion = ord(user_response) - ord('a')
    all_choices = question["options"]
    question_score = 0

    if all_choices[input_conversion] == question["answer"]:
        question_score = points_per_question    
  
    print(show_feedback(all_choices[input_conversion], question["answer"]) + "\n")
    return question_score


"""return formatted report of full round of game"""

def show_summary(score, total_score):
    percentage = (score / total_score) * 100
    if percentage > 50 :
        return f"Congratulation✅️✅️✅️✅️✅️✅️✅️✅️!!! YOU'RE ABOVE PASS MARK\n your score is: {score:<20} [{percentage:.2f}%]"
    else :
        return f"OOPSS ❌❌❌!!! YOU'RE BELOW PASS MARK\nYour score is: {score:<20} [{percentage:.2f}%]"



"""Load json formatted file into variable questions and return it"""

def load_questions(file_path):
    if os.path.exists(file_path + ".json"):
        with open(file_path + ".json", "r") as file:
            try:
                questions = json.load(file)
                return validate_question(questions)

            except json.JSONDecodeError:
                print(f"Empty or Broken file")
                return []
    else:
        print(f"there is no {file_path.title()} Question in this working directory")
        return []


if __name__ == "__main__":
    main()