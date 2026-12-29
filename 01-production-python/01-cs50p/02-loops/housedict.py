students = {
    "Harry": "Gryffindor",
    "Hermoine": "Gryffindor",
    "Draco": "Slytherin",
    "Ron": "Gryffindor"
}

for student in students: # prints only the keys
    print(student)

for student in students:
    print(student, students[student], sep=', ') # prints keys and values seperated by comma