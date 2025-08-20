
import random
tries =0

actual = random.randint(1,100)
print("I'm thinking of a number between 1 and 100.")

while True:
    tries+=1
    guess = int(input("Take a guess: "))
    if guess > 100 or guess < 1:
        print('Please make a guess within the range of 1 to 100')
        continue
    if guess > actual:
        print('Too high.')
    elif guess< actual:
        print('Too low.')
    else:
        print('You got it in {0} tries'.format(tries))
        break
    
  
  



















