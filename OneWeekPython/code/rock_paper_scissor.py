import random

num = random.randint(1,3)
if num == 1:
    comp_move = 'rock'
elif num ==2:
    comp_move = 'paper'
else:
    comp_move = 'scissor'

user_input = input('Please input your move, rock, paper or scissor ').lower()
print(f'Your move is {user_input} \n' )
print(f'Computer move is {comp_move} \n')

if comp_move == user_input:
    print('Tie \n')
elif user_input == 'rock' and comp_move == 'paper':
    print('You lose \n')
elif user_input == 'rock' and comp_move == 'scissor':
    print ('You win \n')
elif user_input == 'paper' and comp_move == 'rock':
    print('You win\n')
elif user_input == 'paper' and comp_move == 'scissor':
    print('You lose \n')
elif user_input == 'scissor' and comp_move == 'rock':
    print('You lose \n')
else:
    print('You win \n')
 
