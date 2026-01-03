# Python quiz game 

questions = ("Who is the NBA player with the most rings?: ",
             "Who is the all-time leading scorer in the NBA?: ",
             "Which team won the first ever NBA Championship?: ",
             "How many three-pointers did Shaq make in his entire career?: ",
             "What year was the three-point line introduced to the NBA?: ")

options = (("A. Micheal Jordan", "B. LeBron James", "C. Kobe Bryant ", "D. Bill Russell "), 
           ("A. LeBron James", "B. Kobe Bryant", "C. Kareem Abdul-Jabbar", "D. Karl Malone"), 
           ("A. Boston Celtics", "B. Los Angeles Lakers", "C. Philadelphia Warriors", "D. San Antonio Spurs"), 
           ("A. 1 Three", "B. 7 Threes", "C. 11 Threes", "D. 27 Threes"), 
           ("A. 1985-86 season", "B. 1979-80 season", "C. 1990-91 season", "D. 1980-81 season"))

answers = ("D", "A", "C", "A", "B")

guesses = []

score = 0

question_num = 0

for question in questions:
    print("---------------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, or D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score +=1
        print("CORRECT!")
    else:
        print("WRONG!")
        print(f"{answers[question_num]} is the correct answer.")
    question_num += 1



print("---------------------------")
print("RESULTS")
print("---------------------------")

print("answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")