year = input('What year were you born? ')
if not year.isnumeric():
    year = input('That is not a number, please input the year you born agian:  ')
year = int(year)

print (f'Your were born {2022 - year} years ago')
