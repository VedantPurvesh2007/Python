QUESTION = [
    "Who am I according to Gita?",
    "What does Krishna say about anger?", 
    "How to find peace?",
    "What is the right path?",
    "Why should I fight struggles in life?"
] 

ANSWER = {
    QUESTION[4]: "Fight to grow spiritually",
    QUESTION[2]: "Peace comes from detachment",
    QUESTION[0]: "You are the eternal soul",
    QUESTION[3]: "Follow your dharma",
    QUESTION[1]: "Anger destroys wisdom"
}

for question_number , Question in enumerate(QUESTION,1):
    print(f'{question_number}:{Question}')
    
CHOICE =  (int(input('\nEnter QUESTION NUMBER:'))) -1 # THIS IS NOW WHOLE KIND OF EXPRESSION. BEHAVIOR OF EXPRESSION -> :FIRST IT SOLVE BRACKET LIKE USER ENTER NUMEVER FOR E.G USER ENTER 1 SO, IN INPUT IT'S LIKE '1' IN STRING THEN IT COVERTS IT INTO 'int' AND THEN FINAL EXPRESSION IS 1-1 = 0 AND THAT MEANS QUESTION NUMBER 0 <- AS PER LIST INDEXING. 

SELECTED_Q = CHOICE

print(f"\nKRISHNA'S SAY'S -> {ANSWER[QUESTION[SELECTED_Q]]}")