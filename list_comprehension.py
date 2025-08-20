

double = [x**2 for x in range(1,11)]
print(double)


if 2 not in double:
    print('2 is not in double list')
else:
    print('2 is in double list')

def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=' ')
    
    print()
    if 'apt' in kwargs:
        print(f"{kwargs.get('street')} {kwargs.get('apt')}")
    else:
        print(f"{kwargs.get('street')}")
    
    print(f"{kwargs.get('city')} {kwargs.get('state')} {kwargs.get('zip')}")


shipping_label('Dr.', 'Spongebob', 'Squarepants',
                street='123 fake street',
                apt='Apartment 123',
                city='Sahiwal',
                state='Punjab')










