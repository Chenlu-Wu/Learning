hight = float (input('Please input your hight in inches \t'))
weight = float (input('Please input your weight in lbs \t'))

bmi = weight * 703/hight ** 2

print(f'Your bmi is {bmi} \n')

if bmi < 16:
    print('Severely UnderWeight')
elif bmi < 18.4:
    print('UnderWeight')
elif bmi < 24.9:
    print('Normal')
elif bmi < 29.9:
    print('Overweight')
elif bmi <34.9:
    print('Moderately Obese')
elif bmi < 39.9:
    print('Severely Obese')
else:
    print ('Mobidly Obese')
