from random import randint

num_dice = int(input('How many dice you play? '))
side_dice = int(input('How many sides of a dice? '))

while True:
    result = '|'
    for time in range(num_dice):
        rand = randint(1, num_dice)
        result += f'{rand}|'

    print(result)

    reply = input('Do you want to continue? Press "q" to exit ')
    if reply == 'q':
        break


