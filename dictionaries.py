student = {
    "name": "John Doe",
    "age": 20,
    "grade": "A",
    "marks": [90, 85, 92],
    "subjects": ("Math", "Science", "English"),
}





student["marks"] = [95, 85, 92]  # Update marks
student["age"] = 21  # Update age



print("Student Name:", student)


print("Type of student:", type(student))  # Output: <class 'dict'>

print(len(student))  # Output: 5

print(student["name"])  # Output: John Doe

print(student.get("year"))  # Output: None



del student["grade"]  # Remove grade
print(student)  




users = {
    "user1": {"name": "Alice", "age": 25},
    "user2": {"name": "Bob", "age": 30},

}
print(users["user1"]["name"])  # Output: Alice 


student = {
    "name": "John Doe",
    "age": 20,
    "is_enrolled": True,
}
print(list(student.keys()))  # Output: ['name', 'age', 'is_enrolled']
print(student.values())  # Output: dict_values(['John Doe', 20, True])
print(student.items())  # Output: dict_items([('name', 'John Doe'), ('age', 20), ('is_enrolled', True)])
print(student.update({"age": 21}))  # Output: 21
print(student)  # Output: {'name': 'John Doe', 'age': 21, 'is_enrolled': True}