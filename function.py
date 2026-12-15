#function parameters

def student(name):   #parameter
    print("My name is", name)

student("Karim")
student("Rahman")  #argument
student("Hasan")



#Multiple Parameters


def add(a, b):
    print(a + b)

add(10, 20)
add(50, 30)


#Return

def add(a, b):
    return a + b

result = add(10, 20)

print(result)




def add(a, b):
    return a + b

x = add(10, 20)
y = add(5, 5)

print(x + y)




#Default Parameter

def student(name, age=18):
    print("Name:", name)
    print("Age:", age)

student("Rahman",30)
student("Karim", 22)