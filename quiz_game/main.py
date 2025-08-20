



questions = (
    "What is the primary use of the os module in Python?",
    "Which Python library is commonly used for data manipulation and analysis?",
    "What is the role of Flask in Python development?",
    "Which tool is used to orchestrate containers in production?",
    "Which method is used in Python to read a file line-by-line?"
)


options = (
    ("A. Web scraping", "B. Operating system interaction", "C. Image processing", "D. GUI development"),
    ("A. NumPy", "B. Pandas", "C. Seaborn", "D. Matplotlib"),
    ("A. Machine learning", "B. Data visualization", "C. Web framework", "D. Package manager"),
    ("A. Docker Compose", "B. Flask", "C. Kubernetes", "D. Jenkins"),
    ("A. file.read()", "B. file.readlines()", "C. file.readfile()", "D. file.readline()")
)

answers = (
    "B",
    "B",
    "C",
    "C",
    "D"
)
guesses = []
dashes = 50
question_index = 0
score = 0
for question in questions:
    print('-'*dashes)
    print(question)
    for option in options[question_index]:
        print(option)
        
    guess = input('Give your Guess(A,B,C,D): ').upper()
    guesses.append(guess)
    if guess == answers[question_index]:
        print("Correct!")
        score+=1
    else:
        print('INCORRECT!')
    question_index+=1

print('-'*dashes)
print(' '*22,'Result',' '*22)

print('-'*dashes)

print('answers: ')
for answer in answers:
    print(answer, end='  ')
print()
print('guesses: ')
for guess in guesses:
    print(guess,end = '  ')

print()
print(f'Your score is: {(score/len(questions))*100}')









