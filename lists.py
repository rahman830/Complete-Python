num1 = 10
num2 = 20
num3 = 30
num4 = 40


print(num1, num2, num3, num4)




fruits = ['apple', 'banana', 'cherry', 'date']

print(fruits)
print(type(fruits))  # Output: <class 'list'>


#change element
fruits[0] = 'avocado'
print(fruits)  # Output: ['avocado', 'banana', 'cherry', 'date']


print(fruits[1:3])  
print(fruits[-2:-1])  


num = [10, 20, 30, 40, 50]
num.append(60)  #append extra add
print(num)  # Output: [10, 20, 30, 40, 50, 60]



num.insert(2, 25)  #insert element
print(num)  # Output: [10, 20, 25, 40,


num.remove(30)  #remove element
print(num)  # Output: [10, 20, 40, 50, 60]


num.clear()  #clear all element
print(num)  # Output: []

