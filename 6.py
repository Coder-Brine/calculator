# Greeting function
def greetings(name):
    print(f"Hello {name}\nHow are you?")


name = input("Enter your name: ")
greetings(name)  # applying function

# ------------X----------- #

# Calculator functions


def add(x, y):
    result = x + y
    print(f"So, here you are adding {x}, {y}")
    print(f"Your result is: {result}")


def sub(x, y):
    result = x - y
    print(f"So, here you are subtracting {x}, {y}")
    print(f"Your result is: {result}")


def mul(x, y):
    result = x * y
    print(f"So, here you are multiplying {x}, {y}")
    print(f"Your result is: {result}")


def division(x, y):
    if y == 0:   
        print("Error! Division by zero is not allowed.")
    else:
        result = x / y
        print(f"So, here you are dividing {x}, {y}")
        print(f"Your result is: {result}")



num1 = float(input("Enter a number: "))
num2 = float(input("Enter another number: "))


print("Choose operation:")
print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division")
choose = input("Choose (1,2,3,4): ")


if choose == "1":
    add(num1, num2)
elif choose == "2":
    sub(num1, num2)
elif choose == "3":
    mul(num1, num2)
elif choose == "4":
    division(num1, num2)
else:
    print("Invalid choice")
