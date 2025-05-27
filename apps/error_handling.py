# python error handling
# define error
# errors occur when a program encounters unexpected situations during execution 

#types of errors
# syntax error
#runtime error 5/0
#logical error 

# block of codes try, except, else, finally
# help uis deal with errors

#try block  put code that u expect to have an error
#might rise an exception
#except enables to handle exceptions that would have happened in try 
# else runs if no exceptions occurs
# finally code that runs whether error occurs or not


#example try to divide 5/0(cause zerodivisionerror)
try:
    result = 5 / 2
except ZeroDivisionError:
    print('cannot divide by zero')
    
else: 
    print('division successful', result)
    
finally:
    print('run completed')
    
    
    #exercise : raise a custom exception that checks for positive numbers

# Step 1: Create a custom exception
class NotPositiveError(Exception):
    """Raised when the input number is not positive."""
    pass

# Step 2: Define a function to check for a positive number
def check_positive_number(number):
    if number <= 0:
        raise NotPositiveError("Error: The number must be positive.")
    else:
        print(f" {number} is a positive number.")

# Step 3: Test the function
try:
    num = int(input("Enter a number: "))
    check_positive_number(num)
except NotPositiveError as e:
    print(e)
except ValueError:
    print("Please enter a valid integer.")

    #exercise : raise a custom exception that checks for positive numbers

