# return values
# define return 
# return  statement ends the function execution and sends the value back.

#return multiple values

def get_stats(x, y):
    return x + y, x - y
sum_value, subtract_value = get_stats(20, 12)

print('sum: ', sum_value)
print('subtract: ', subtract_value)



#exercise , use return to divide two values using the function
def get_division_stats(a, b):
    return a / b, a % b  # returns quotient and remainder

quotient, remainder = get_division_stats(20, 6)

print('quotient:', quotient)
print('remainder:', remainder)

#exercise , use return to divide two values using the function
def get_division(h, g):
    return h / g  # returns the result of division

# Call the function and store the result
division_result = get_division(20, 4)

print('division:', division_result)

