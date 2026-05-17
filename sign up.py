print('Sign Up')
print('Create Username: ')
username = input()
while True:
    print('Create Password: ')
    password = input()

    if len(password) < 8:
        print('Password is less than 8 characters!')
    else:
        print('Password Created Successfully!')
        break

print('Sign in to server')

while True:
    username1 = input('Enter your username: ')

    if username1 != username:
        print('Username not valid')
    else:
        print('Username Valid')
        break


while True:
    password1 = input('Enter your password: ')
    
    if password1 != password:
        print('Password Incorrect, Try again' )
    else:
        print('Login Successful, Welcome home ' + username)
        break

