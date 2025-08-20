

foods = []
prices = []
total = 0

while True:
    food = input('Enter a food to buy (q to quit): ')
    if food.lower() == 'q':
        break
    price = float(input(f'Enter price of a {food}: $'))
    prices.append(price)
    foods.append(food)
        
print('----- Your Cart -----')
for food in foods:
    print(food, end=' ')
print()

for price in prices:
    total+=price
print(f'Your Total: ${total}')












