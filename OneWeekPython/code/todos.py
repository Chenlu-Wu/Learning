header = """
  _____         _           
 |_   _|__   __| | ___  ___ 
   | |/ _ \ / _` |/ _ \/ __|
   | | (_) | (_| | (_) \__ \\
   |_|\___/ \__,_|\___/|___/
                            
"""
print(header)

todos = []
completed = []

while True:
    
    command = input('Enter a command. Type "h" for help: ')
    if not command.isnumeric():
        if command == 'q':
            print(f'Today you completed {len(completed)} todos: ')
            for complete in completed:
                print(f'* {complete}')
            break
    
        elif command == 'h':
            print('*' * 30)
            print ('TODO LIST HELP \nType \'q\' to quit \nTo add a todo to the list, type it and hit enter\nTo complete a todo enter its number')
            print('*' * 30)
        else:    
            todos.append(command)
            for i in range(len(todos)):
                print(f'{i+1}) {todos[i]}')
    else:
        if int(command) >len(todos) or int(command) < 0:
            print('Invalid input, please input the task number')
        else:
            completed.append(todos.pop(int(command) - 1))


        