
#if elif else statement

age = 10
if (age >= 18):
    print("You are an adult.")
else:
    print("You are a minor.")


marks = 65
if (marks >= 90):
    print("You got an A grade.")
elif (marks >= 80):
    print("You got a B grade.")
elif (marks >= 70):
    print("You got a C grade.")
else:
    print("You got a D grade.")


#Nested Condition
age = 15

if age >= 18:
    print("Adult")

    if age >= 20:
        print("You are 20+")

else:
    print("Not Adult")

