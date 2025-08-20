

def add(f,s):
    
    print('Result: ', f+s)
def sub(f,s):
    print('Result: ',f-s)
def div(f,s):
    print('Result: ',f/s)
def multiply(f,s):
    print('Result: ',f*s)


while True:
    choice = input('What do you want to do? (+, -, *, /) and "q" to Exit ')
    try:
        if choice == "q":
            break
        first_num = float(input('Enter first number: '))
        second_num = float(input('Enter second number: '))
       
        if choice == '+':
            add(first_num,second_num)
        elif choice == '-':
            sub(first_num,second_num)
        elif choice == '/':
            div(first_num,second_num)
        elif choice == '*':
            multiply(first_num,second_num)
        
        else:
            print('Please enter correct numbers like: 1,2.5,8.9,12...')
    except ValueError:
        print("Invalid input! Please enter a valid number.")
    except KeyboardInterrupt:
        print("\nInput cancelled by user.")




