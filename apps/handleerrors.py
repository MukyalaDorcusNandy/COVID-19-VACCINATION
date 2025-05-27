
#write a program to handle errors, the program should ask for two numbers using input and then 
#divides them .use an infinite loop to keep asking until input is provided 
while True:
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 / num2
        print(f"The result is: {result}")
        break  # Exit loop after successful division
    except ValueError:
        print("Invalid input. Please enter numeric values.")
    except ZeroDivisionError:
        print("Cannot divide by zero. Try again.")
