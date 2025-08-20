

food = {
    "fries": 100.99,
    'pizza': 1999.9,
    
    'pasta': 799.99,
    'lemonade': 199.99,
    'mint': 299.99,
    'burger': 399.99
}

print('-'*10,' MENU ', '-'*10)

for k, v in food.items():
    print(f"{k:10}: Rs {v:,.2f}")
    
print('-'*26)
cart = []
while True:
    item = input('Select an item (q to quit): ').lower()
    
    if item == 'q':
        break
    if food.get(item) is not None:
        cart.append(item)
        
       
print('------ YOUR ORDER ------')
total = 0
orders = {}
for item in cart:
    orders.update({item:cart.count(item)})
    
    total += food.get(item)
for order,count in orders.items():
    print(order,f'x{count}',end=' ')
print()
print(f"Total is Rs. {total}")
    
        
    
    





















