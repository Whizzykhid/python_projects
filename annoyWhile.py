print('Hello world ');
print('What is your name? ')
name = input()
print('Nice to meet you ' + name)
print('Whats your age ' + name + '?')
age = input()
print('Oh, then you were born on ' + str(2026 - int(age)) + ' ,Right?')
reply = input()
if reply == 'Yes':
    print('Alright ' + name + ' It was nice meeting you')
else:
    print('My bad!, Im a fool')

print('Now, follow my instructions..., Say "I am a fool"')
task = ''
while task != 'I am a fool':
    task = input()
    if task != 'I am a fool':
        print('Nope, retype')
print('Good, Thank you')    

while True:
    print('Pls reenter your name? ')
    name1 = input()
    if name1 != name:
        continue
    print('Welcome back, ' + name1 + ', Input your password: ')
    password = input()
    if password != '12345':
        print('Nope, youre not ' + name1 )
    else:
        break
print('Access Granted! ')