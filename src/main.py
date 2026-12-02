def get_weather(temp):
    if temp > 20:
        return "Its a hot day"
    else:
        return "Its a cold day"


def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def is_prime(num):
    if num < 2:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True
