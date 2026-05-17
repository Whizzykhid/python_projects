spam = ['Cat', 'Rat', 'Hen', 'Fish']
second = spam[1:3]
first = spam[0]
spam[2] = 'Dog'
print(f'The {second} is afraid of the {first}')
print(f'The list contains {len(spam)} items')
print(spam)

catNames = []
while True:
    print('Enter the name of cat ' + str(len(catNames) + 1) + 
      ' (Or enter nothing to stop.):')
    name = input()
    if name == '':
        break
    catNames = catNames + [name]  # list concatenation
print('The cat names are:')
for name in catNames:
    print('  ' + name)