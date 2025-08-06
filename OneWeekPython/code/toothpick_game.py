
print ('Welcome to the toothpick game!!!')

# Enter player names
player_name_1 = input('What is the player 1"s name? ')
player_name_2 = input('What is the player 2"s name? ')

#Enter the total toothpick value 
remainToothPickVal = int(input('How many toothPick in total you want to play? '))

# while true loop
while True:
    player1_value = int(input(f'{player_name_1}, How many toothpick you choose? '))
    while (player1_value < 1 or player1_value > 3 or remainToothPickVal < player1_value):
        player1_value = int(input('Invalid number, please choose a number between 1 and 3, and make sure the picked value cannot exceed remainToothPickVal '))
    remainToothPickVal -= player1_value
    if remainToothPickVal == 0:
        print(f'{player_name_1} win!!!')
        break
    print(f'The remaining tooth pick value is {remainToothPickVal} ')

    player2_value = int(input(f'{player_name_2}, How many toothpick you choose? '))
    while (player2_value < 1 or player2_value > 3 or remainToothPickVal < player2_value):
        player2_value = int(input('Invalid number, please choose a number between 1 and 3, and make sure the picked value cannot exceed remainToothPickVal '))
    remainToothPickVal -= player2_value
    if remainToothPickVal == 0:
        print(f'{player_name_2} win!!!')
        break
    print(f'The remaining tooth pick value is {remainToothPickVal} ')


   

    
        

# Ask player 1 and player 2's toothpick number

# check input value is valid and use while loop to allow player re choose the number if the number is not valid

# check the remaining toothpick value, if 0, print the winner name