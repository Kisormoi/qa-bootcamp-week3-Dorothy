x = 10
y = 30

#Comparison operators

#Simple if statement
if x>y:
    print(f'{x} is greater than {y}')

#if/else statement
if x>y:
    print(f'{x} is greater than{y}')
else:
    print(f'{y} is greater than{x}')

#elif statement
if x>y:
    print(f'{x} is greater than {y}')
elif x==y:
    print(f'{x} is equal to {y}')
else:
    print(f'{y} is greater than{x}')

#Nested if statement
if x>2:
    if x<= 10:
        print(f'{x} is greater than 2 and less than or equal to 10')

#Logical operators

#AND
if x>2 and x<=10:
    print(f'{x} is greater than 2 and less than or equal to 10')

#OR
if x>2 or x<=10:
    print(f'{x} is greater than 2 and less than or equal to 10')

#NOT
if not (x==y):
    print(f'{x} is not equal to {y}')

#Membership operators

#in

numbers = [1, 2, 3, 4, 5]

if x in numbers:
    print(x in numbers)

#not in

numbers = [1, 2, 3, 4, 5]

if x not in numbers:
    print(x not in numbers)

# is

if x is y:
    print(f'{x} is {y}')

# is not    
if x is y:
    print(f'{x} is not {y}')