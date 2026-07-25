print("Welcome to the calculator program!")
print("Please enter two inputs and and operator(+,-,*,/)")
num1 = int(input("enter number:"))
num2 = int(input("enter number:"))
operator = input("enter operator:")
if operator == '+':
 print (num1 + num2)
elif operator == '-':
 print(num1 - num2)
elif operator == '*':
 print(num1 * num2)
elif operator == '/':
    if num2 == 0:
        print("Divisor cannot be 0")
    else:
        print(num1/num2)

else:
    print("Invalid operator")