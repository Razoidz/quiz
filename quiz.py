import random
import os
import platform

def clear_screen():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

questions = [
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    {
        "question": "What is 2 + 3?",
        "options": ["5", "4", "8", "9"],
        "answer": "5"
    },
    {
        "question": "What is 2 + 4?",
        "options": ["2", "4", "5", "6"],
        "answer": "6"
    },
    {
        "question": "What is 4 + 3?",
        "options": ["8", "4", "7", "6"],
        "answer": "7"
    }
]


def accept_user_answers():
  
    while True:
        
        try:
            user_answer = int(input("What is your answer? "))
            return user_answer
        
        except ValueError:
            print("Enter a valid number. ")

def display_question_and_option(questions):
    shuffled_questions = questions.copy()
    random.shuffle(shuffled_questions)
    score = 0
    print("========================================")
    print("                PYTHON                  ")
    print("========================================\n")
    for index,question in enumerate(shuffled_questions):
        print(f"Question {index+1} of {len(shuffled_questions)}\n")
        print(f"{question["question"]}\n") 
        for index, option in enumerate(question['options']):
            print(f"{index+1}. {option}")
        answer = str(accept_user_answers())
        if answer == question["answer"]:
            score += 1
            print(f"Your answer: {answer} \n")
            print(f"✓ Correct!")
            print(f"----------------------------------------")
        else:
            print(f"Your answer: {answer} \n")
            print(f"✗ Wrong!")
    print("----------------------------------------")
    print("QUIZ COMPLETE")
    print("----------------------------------------\n")
    print(f"Your score: {score} / 4 \n")
    print(f"Percentage: {score/4*100}%")
    print("========================================")
    print("          Thanks for playing!           ")
    print("========================================\n")

        
    
def menu():
    clear_screen()
    while True:
        print("========================================")
        print("                PYTHON                  ")
        print("========================================")
        print("1. Start Quiz")
        print("2. Exit")

        menu_input = input("Enter your choice")
        if menu_input == '1':
            clear_screen()
            display_question_and_option(questions)
            input("\nPress Enter to try again...")
        elif menu_input == '2':
            clear_screen()
            break
        else:
            print("Choose 1 or 2..")
            input("\nPress Enter to try again...")
menu()