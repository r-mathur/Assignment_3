#Factorial of a number
def factorial(number):
    result =1
    for i in range(1,number+1):
        result = result*i
    return result

entered_number = input('Enter a number: ')
res = factorial(int(entered_number))
print('Factorial of {} is: {}'.format(entered_number,res))