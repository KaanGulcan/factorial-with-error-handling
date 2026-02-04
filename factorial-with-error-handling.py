def factorial(number):
    if number < 0:
        raise ValueError("You cannot enter negative numbers")
    
    if number == 0 or number == 1:
        return number
    else:
        return number * factorial(number-1)
    
try:
    number = int(input("Enter a number to calculate the factorial: "))
    value = factorial(number)
    print(value)
except ValueError as err:
    print(err)