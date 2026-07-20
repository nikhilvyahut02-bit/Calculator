# 3 step to build calculator program
# 1 function for operations
# 2 user input
# 3 print result

# step 1 create function for operations
# function to add two numbers
def add(x, y):
    return x + y

# function to subtract two numbers
def subtract(x, y):
    return x - y

# function to multiply two numbers
def multiply(x, y):
    return x * y

# function to divide two numbers
def divide(x, y):
    return x / y

# function to average two numbers
def average(x, y):
    return (x + y) / 2

# step 2 user input
print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Average")

select = input("Enter choice(1/2/3/4/5): ")

# step 3 print result
if select == '1':
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("Result:", add(num1, num2))
elif select == '2':
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("Result:", subtract(num1, num2))
elif select == '3':
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("Result:", multiply(num1, num2))
elif select == '4':
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("Result:", divide(num1, num2))
elif select == '5':
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("Result:", average(num1, num2))
else:
    print("Invalid input")