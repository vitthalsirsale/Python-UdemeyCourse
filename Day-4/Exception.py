# try:
#     num = int(input("Enter a number: "))
#     print(10 / num)

# except:
#      print("Something went wrong")

# Handling Specific Exceptions
try:
    num = int(input("Enter a number: "))
    print(10 / num)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Invalid input")

finally:
    print("I will execute always!")