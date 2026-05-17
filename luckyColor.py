import random

print("Let's determine your lucky color!")
name = input('Enter your name ')
def getAnswer(answerNumber):
    if answerNumber ==  1:
        return 'Blue'
    elif answerNumber == 2:
        return 'Red'
    elif answerNumber == 3:
        return 'Yellow'
    elif answerNumber == 4:
        return 'Green'
    elif answerNumber == 5:
        return 'White'
    elif answerNumber == 6:
        return 'Black'
    else:
        return 'Unknown'
    
r = random.randint(5, 10)
luckyColor = getAnswer(r)
print(f'Okay, {name}.. Your lucky color is {luckyColor}')