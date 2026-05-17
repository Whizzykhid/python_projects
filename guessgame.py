import random
r = random.randint(1, 20)
print ("I am thinking of a number between 1 and 20.")

for guessesTaken in range(1, 7):
    guessedNumber = input('Take a guess: ')
    if int(guessedNumber) < r:
        print('Your guess is too low.')
    elif int(guessedNumber) > r:
        print('Your guess is too high')
    else:
         break
    
if int(guessedNumber) == r:
    print(f'Good job, you guessed my number in {guessesTaken} guesses!')
else:
    print(f'Nope, I was thinking of {r}')
        

