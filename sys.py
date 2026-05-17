import sys

spam = ''
spam = input('Input spam num(Should be less then 5): ')
if spam == 1:
    print('Hello')
elif spam ==2:
    print('Howdy')
else:
    print ('Greetings')


while True:
    print('Type exit to exit.')
    response = input()
    if response == 'exit':
        sys.exit()
    print('You typed ' + response + '.')


