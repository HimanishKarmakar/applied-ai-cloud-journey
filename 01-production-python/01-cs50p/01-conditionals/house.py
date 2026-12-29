def main():
    student = input("What's your name?: ")
    house_detect(student)



def house_detect(name):
    match (name):
        case "Harry" | "Hermoine" | "Ron":
            print("Gryffindor")
        case "Draco":
            print("Slytherin")
        case _:
            print("Who?")


main()