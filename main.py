

temp = float(input('What is the temp: '))

is_raining = input('Is it raining: ') == 'Yes'

if temp >35 or temp < 0 or is_raining:
    print('The outdoor event is cancelled')
else:
    print('The outdoor event is still scheduled')

temp = 20
is_sunny = True

if temp>= 28 and is_sunny: 
    
    print('It is HOT outside 🥵',)
    print('It is Sunny ☀️')
elif temp <=0 and is_sunny:
    
    print('It is cold outside 🥶')
    print('It is Sunny ☀️')
elif 28 > temp > 0 and is_sunny:
    print('It is warm outside 😀')
    print('It is Cloudy ☁️')
    
if temp>= 28 and not is_sunny: 
    
    print('It is HOT outside 🥵',)
    print('It is Cloudy ☁️')
elif temp <=0 and not is_sunny:
    
    print('It is cold outside 🥶')
    print('It is Cloudy ☁️')
elif 28 > temp > 0 and not is_sunny:
    print('It is warm outside 😀')
    print('It is Cloudy ☁️')


num = float(input('Enter a number for ternary ifelse: '))
print('Positive' if num > 0 else "Negative")

print('Even' if num%2==0 else 'Odd')

b = 36

print('YOur number is greater then my number' if num > b else 'Your number is smaller then my number')

user_role = input('What is your role at the company? ')
print('Full Access' if user_role == 'admin' else 'Limited Access')






