print('WELCOME TO OUR USELESS STORE \n********************************** \n')
item = input('What item are you purchasing\t')
price = input('What is hte price of taco\t')
quantity = input(f'How many {item} are you buying\t')

print (f'Added {quantity} {item}(s) to shoping cart \n' )
print(f'Subtotal: ${float(price) * float(quantity)}')
