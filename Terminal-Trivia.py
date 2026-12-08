"""
File Name: Terminal-Trivia.py
Contributers: Kyle Curtiss, Carson Weldy, Isaiah Gonzales
Section: F26
Description: This is a trivia game that plays entirely in the terminal. 
This program also allows the user to write more questions to the csv file.
"""
import csv
import random

#Displays the question and the answer choices, it then returns the question dictionary.
def question_display(path):
    qdict = random_question(path)  #make random_question return a dict preferabbly  ex.  {"Question", "question":"A", "answer": "B", "answer": "C", "answer": "D", "answer"}
    
    print(f"{qdict[0]["question"]}\n" f"   A. {qdict[0]["A"]}\n" f"   B.{qdict[0]["B"]}\n" f"   C.{qdict[0]["C"]}\n"f"   D.{qdict[0]["D"]}\n" )
    return qdict

def main():
    path = "questions(in).csv"
    print("Welcome to Terminal Trivia!")
    print("Five Mulitple-Choice Questions!")
    print("Five Chances to Prove Your Intelligence!")
    option = input("Enter 1 to play, 2 to write a question, and 3 to quit: ")
    while option not in ("1","2","3"):
        option = input("Invalid Input, Enter 1 to play, 2 to write a question, and 3 to quit:  ")
    if option == "2":
        question_write(path)

    elif option == "1":
        score = 0
        
        for i in range(5):
            question = question_display(path)
            if check_answer(question_answer(), question) == True:
                score += 1
                print("Correct!")
            else:
                print("Incorrect!")

        print(f"Quiz finished. Your score is {score}/5.")
    elif option == "3":
        print("Goodbye!")

main()

