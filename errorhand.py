try:
    a = int(input("Enter a number: "))
    b = 10/a
    print("Result:", b)
except:
    print("An error occurred. Please check your input.")



try:
    a = int(input("Enter a number: "))
    b = 10/a
    print("Result:", b)
except ValueError:
    print("Invalid input. Please enter a valid integer.")

except ZeroDivisionError:
    print("Division by zero is not allowed. Please enter a non-zero integer.")