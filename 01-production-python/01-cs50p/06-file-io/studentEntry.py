import csv

name = input("Enter Name: ")
home = input("Enter Home: ")

with open("studentRecord.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "home"]) # writer()/DictWriter() writes to the .csv file.
    writer.writerow({"name": name, "home": home}) # fieldnames already checks the order at which the values are put so here it can be home, name or name, home.