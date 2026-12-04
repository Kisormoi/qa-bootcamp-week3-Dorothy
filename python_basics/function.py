#Create function

def sayhello(name):
    print(f'Hello {name}')

sayhello('Dorothy')

def sayhello(name = 'Keila'):
    print(f'Hello {name}')

sayhello()

#Return values
def getSum(num1, num2):
    total = num1 +num2
    return total

print(getSum(10, 20))

num = getSum(50, 100)
print(num)

#Lambda function
getSum = lambda num1, num2: num1 + num2
print(getSum(300, 40))
