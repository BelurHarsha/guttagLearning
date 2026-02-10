# Get First Number (float)
# Get Operator (String, +,-, *, /)
# Get Second number (float)

# Check Operator
# If Operator is +
    # Add
# Elif Operator is -
    # Subtract
# Elif Operator is *
    # Multiplication
# Elif Operator is /
    # Division
        # second number is zero, cannot do division, error msg
# Else incorrect operator
    # Error Message

print ("Simple Calculator")
print ("-"*40)

number1 = float(input("Enter First Number: "))
operator = input("Enter +, - , *, / Operator: ")
number2 = float(input("Enter Second Number: "))

print() # blank line for readability

# Check if operators are '+,-,*,/)

if operator == '+' :
    result = number1 + number2
    print(f"The Sum of {number1} + {number2} is : {result}")

elif operator == '-':
    result = number1 - number2
    print (f"The difference of {number1} - {number2} is :{result} ")

elif operator == '*':
    result = number1 * number2
    print (f"The product of {number1} * {number2} is :{result} ")

elif operator == '/':
    if number2 != 0 :
        result = number1 / number2
        print (f"The divison of {number1} * {number2} is :{result} ") 
    else:
        print(f"Number2 cannot be zero, cannot divide by {number1}, please enter a number other than zero : ")

else:
    print (f"Current operator {operator} is invalid:  pls enter valid operator +, - , *, / ")