## TRIVIA QUIZ 

- A terminal based quiz app built on python. Subject specification, random sample, feed back per attempt and auto grading/feedback features. Selected question auto loaded into the game.

## Features

- **main** - Orchestrate the game stages from start to end
- **Play Round** - Runs a single question round, give feedback per question, get points earned per question.
- **Show summary** - Responsible for deciding the pass mark and display formmated full round result to player

## getting stated


### Running the app 

```
python3 main.py
```

The selected subject question(s) is automatically loaded upon subject selection and a random 10 sample questions is selected from the pool of questions for customized experience, if the selected subject does not contain up to 10 question, the app fall back into random selection of the available question(s) and ensure no question is picked twice per-round of full game except the user used play again features.

### Usage

When you run the program, you will see a menu:

```
=======[TRIVIA-QUIZ]======


            Select Subject
            [1] English         [2] Maths
            [3] python          [4] Go
            [5] General Knowledge
        
```

- Choose a subject by selecting its corresponding number, if a valid number is selcted, a sequence of question will be display on the screen, and you will be prompt to enter an answer, you will get an instant feedback on your selection if right/wrong. A summary of your performance will be display at the end of the game and you will be prompt if you want to play again with [y / n] option.

### Data Storage
Questions are loaded as a list of dictionary from json file e.g:
```
[
    {
        "question": "what is 2 + 2",
        "options": ["2", "3", "4", "5"],
        "answer": "4"
    }
]
```

### Possible Improvement
- Keeping track of higher-score
- Missed question re-cap 
