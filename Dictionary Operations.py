student = {
    "name": "Jyoti",
    "branch": "CSE",
    "semester": 3,
    "marks": 98
}

print("Student Details:")

for key, value in student.items():
    print(key.capitalize(), ":", value)

student["marks"] = 99
student["college"] = "VTU"
student["mobile number"] = 9108765467

print("\nUpdated Student Details:")

for key, value in student.items():
    print(key.capitalize(), ":", value)