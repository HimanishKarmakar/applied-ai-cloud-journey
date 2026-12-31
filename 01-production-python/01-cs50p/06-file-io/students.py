import csv

def display_student():
    with open("students.csv") as file:
        for line in file:
            name, house = line.rstrip().split(",") # split() comes with strings.
            print(f"{name} is in {house}")

def workable_student():
    students = []
    with open("students.csv") as file:
        for line in file:
            name, house = line.rstrip().split(",")
            student = {"name": name, "house": house}
            students.append(student)

    """
    def getName(student):
        return student["name"]

    def getHouse(sudent):
        return student["house"]

    for student in sorted(students, key=getHouse, reverse=True): # sorted() sorts the dictionary with the key getName/getHouse.
        print(f"{student['name']} is in {student['house']}") # '' to not confuse python between 'keys' and "text".
    """

    # lambda function to simplify getting keys for dictionary further.
    for student in sorted(students, key=lambda student: student['name']): # lambda function has no name.
        print(f"{student['name']} is in {student['house']}")
    
def csv_Reader():
    students = []
    with open("students.csv") as file:
        reader = csv.reader(file)
        for name, house in reader:
            students.append({"name": name, "house": house})

    for student in sorted(students, key=lambda student: student['name']):
        print(f"{student['name']} is in {student['house']}")

def csv_dictReader():
    students = []
    with open("studentDict.csv") as file:
        reader = csv.DictReader(file) # Code won't break no matter how many additions done in .csv file.
        for row in reader:
            students.append({"name": row["name"], "house": row["house"]})
    
    for student in sorted(students, key=lambda student: student['name']):
        print(f"{student['name']} is in {student['house']}")
    


#display_student()
#workable_student()
#csv_Reader()
csv_dictReader()