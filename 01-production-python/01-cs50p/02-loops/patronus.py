students = [
    {"name": "Hermoine", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russel terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None},
]

"""
students = {
    "Name": ["Hermoine", "Harry", "Ron", "Draco"],
    "House": ["Gryffindor", "Gryffindor", "Gryffindor", "Slytherin"],
    "Patronus": ["Otter", "Stag", "Jack Russel terrier", ""]
}
"""

for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")