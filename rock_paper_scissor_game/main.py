import random


options = ('rock','paper','scissor')


choice = None



while True:
    computer = random.choice(options)
    choice = input('Enter a choice (rock, paper, scissor) or (q to quit): ').lower()
    while choice not in options:
        if choice == 'q':
            break
        choice = input('Please choose from (rock, paper, scissor) or (q to quit): ').lower()
    
    if choice == 'q':
        print('Bye!')
        break       
        
    if choice == 'rock' and computer == 'scissor':
        print(f'Computer: {computer}')
        print(f'Your choice: {choice}')
        print('You Win!')
        
    elif choice == computer:
        print(f'Computer: {computer}')
        print(f'Your choice: {choice}')
        print("It's a tie!")

    elif choice=='paper' and computer == 'rock':
        print(f'Computer: {computer}')
        print(f'Your choice: {choice}')
        print('You Win!')
    elif choice=='scissor' and computer == 'paper':
        print(f'Computer: {computer}')
        print(f'Your choice: {choice}')
        print('You Win!')

    else:
        print(f'Computer: {computer}')
        print(f'Your choice: {choice}')
        print('You loose!')














