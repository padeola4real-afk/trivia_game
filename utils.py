"""Responsible for getting valid input from user and return user_response/input"""

def get_input(text, valid_options):
    while True:
        user_response = input(text).lower()
        print()
        if user_response not in valid_options:
            print("Invalid selection! choose again\n")
        else:
            return user_response


"""Return Formmated right/wrong message for each single round attempt"""

def show_feedback(user_response, answer):
    if user_response == answer:
        return "You Nail it ✅️✅️"
    else :
        return f"OPSS!! ❌ The answer is: {answer}"



def validate_question(questions):

    message = "This selected Question is currently not available"

    if isinstance(questions, list):
        if questions:
            for question in questions:
                if "question" not in question or "options" not in question or "answer" not in question:
                    print("The file missing important keys")
                    return []
                return questions
                
        else:
            print(message)
            return []
    else:
        print(message)
        return []
    