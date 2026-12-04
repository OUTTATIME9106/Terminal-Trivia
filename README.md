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
