# Team-10-Capstone-CS116


Workflow
```mermaid
flowchart LR
  User --> Take_Quiz_or_Write_Questions
  Take_Quiz_or_Write_Questions --> Randomly_Generated_Question_x5
  Take_Quiz_or_Write_Questions --> Question_text_file
  Randomly_Generated_Question_x5 --> Take_Quiz_or_Write_Questions
  Question_text_file --> Take_Quiz_or_Write_Questions
```


Contributors-
Kyle Curtiss / OUTTATIME9106
Carson Weldy / cweldy14
Isaiah Gonzales / ksu-gonzalesi


Problem and Users: 
	A user wants to test their trivia knowledge, this program is the best option for that. Any user with the curiosity of wanting to know how good or bad they are at trivia can use this program and will get the knowledge of that after running the program.
  
Core Features:
	The core features of the program would be loading the questions from a file, presenting the questions to the user, it will check to see if their answer is right or wrong and then calculate their final score and present it to the user.

Python Version: 3.14.7

How to run the program:
  python C:\path\to\file\ 

Usage Instructions:
  Download the compressed folder containing Terminal-Trivia.py and questions(in).csv. Extract the archive to any folder. Then open up the command prompt on Windows and enter the command above. Next follow the instructions on screen and play the game.

Known Limitations:
  Each answer must have 4 answer entries. Also, questions are not monitored to see if there are any characters in them.

  



