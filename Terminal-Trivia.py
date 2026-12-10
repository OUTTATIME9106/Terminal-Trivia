"""
File Name: Terminal-Trivia.py
Contributers: Kyle Curtiss, Carson Weldy, Isaiah Gonzales
Section: F26
Description: This is a trivia game that plays entirely in the terminal. 
This program also allows the user to write more questions to the csv file.
"""
import csv
import random

def question_write(path):
    question = input("Enter Question: ")
    A = input("Enter answer A: ")
    B = input("Enter answer B: ")
    C = input("Enter answer C: ")
    D = input("Enter answer D: ")
    answer = input("Enter correct answer (A, B, C, or D)")
    while answer not in ("A", "B", "C", "D"):
        answer = input("Invalid input, correct answer must be entered as A, B, C, or D: ")
    try:
        with open(path, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            #question, answer_a, answer_b, answer_c, answer_d
            writer.writerow([question, A, B, C, D, answer])
        print("Question successfully written to file.")
    except OSError as e:
        print("Something went worng")
        print("An OS-related error occurred while working with files.")
        print("Error type:", type(e).__name__)
        print("Error message:", e)

#Carson, checks if the answer is correct or incorrect and returns True or False.
def check_answer(user_answer, question):
   if user_answer == question['answer']:
       return True
   else:
       return False

#Carson, gets answer from user and makes sure it is one of the prompted answers and returns the users answer.
def question_answer():
   answer = input("Enter your answer(A,B,C,D): ").upper()
   while answer not in ['A', 'B', 'C', 'D']:
       print("Invalid answer. Please enter A, B, C, or D.")
       answer = input("Enter your answer(A,B,C,D): ").upper()
   return answer

#Displays the question and the answer choices, it then returns the question dictionary.
def question_display(path):
    qdict = random_question(path)  #make random_question return a dict preferabbly  ex.  {"Question", "question":"A", "answer": "B", "answer": "C", "answer": "D", "answer"}
    
    print(f"{qdict[0]["question"]}\n" f"   A. {qdict[0]["A"]}\n" f"   B.{qdict[0]["B"]}\n" f"   C.{qdict[0]["C"]}\n"f"   D.{qdict[0]["D"]}\n" )
    return qdict

#Isaiah, grabs a random question from the question csv file.
def random_question(filename="questions(in).csv"):
    questions = []
    used_questions = []
    headers = ["question", "A", "B", "C", "D", "answer"]

    # Read the questions from the CSV file.
    try:
        with open(filename, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file, strict=True)

            if reader.fieldnames != headers:
                print("Invalid question file headers.")
                return []

            for row in reader:
                # Make sure each question has all six fields.
                if None in row or any(row[key] is None or not row[key].strip() for key in headers):
                    continue

                for key in headers:
                    row[key] = row[key].strip()

                row["answer"] = row["answer"].upper()
                if row["answer"] not in ["A", "B", "C", "D"]:
                    continue

                # Do not add the same question more than once.
                question_text = row["question"].lower()
                if question_text not in used_questions:
                    questions.append(row)
                    used_questions.append(question_text)

    except (OSError, csv.Error):
        print("Unable to read the question file.")
        return []

    # There must be at least five valid questions to play.
    if len(questions) < 5:
        print("There are not enough valid questions to play.")
        return []

    selected_questions = random.sample(questions, 1)
    return selected_questions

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

