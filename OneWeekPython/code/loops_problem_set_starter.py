
#  ----------
#    PART 1
#  ----------
word = "supercalifragilisticexpialidocious"

# Write a for loop that prints out each character in the above "word" variable

for char in word:
    print (f'{char} \n')


# Write a while loop that does the same thing!
wordLen = len(word)
idx = 0
while (idx < wordLen):
    print(f'{word[idx]} \n')
    idx += 1

#  ----------
#    PART 2
#  ----------
# Write a while loop that prints the even numbers from 100 to 140 (including 140)
num = 100
while (num <= 140 and num >= 100):
    print(f'{num}')
    num += 2

# Write a for loop that does the same thing (with range())
for i in range(100,141,2):
    print(i)
#  ----------
#    PART 3
#  ----------
# Write a loop that asks a user to input the passphrase "sillygoose" and keeps asking them to do so until they comply:

userInput = input('Plese input the passphrase "sillygoose" ')
while (not userInput == 'sillygoose'):
    userInput = input ('Your input is not "sillygoose", please input the passphrase "sillygoose" ')
print('Thanks for input the correct passphrase')
