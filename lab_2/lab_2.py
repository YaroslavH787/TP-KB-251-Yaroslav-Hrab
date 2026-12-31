import csv
from sys import argv

globalList = []

def printAllList(listForPrinting):
    for item in listForPrinting:
        print(f"Name = {item['name']} | Phone = {item['phone']} | Age = {item['age']} | Group = {item['group']}")

def findPosition(listForFinding, nameForFinding):
    index = 0
    for item in listForFinding:
        if item["name"] < nameForFinding:
            index += 1
        else:
            break
    return index

def addElemToSortedList(listForAdd, newElem):
    positionForIndex = findPosition(listForAdd, newElem["name"])
    listForAdd.insert(positionForIndex, newElem)
    return

def getElement():
    name = input("Please enter the name: ")
    phone = input("Please enter the phone: ")
    age = input("Please enter the age: ")
    group = input("Please enter the group: ")
    return {"name": name, "phone": phone, "age": age, "group": group}

def deleteElem(listForDel, name):
    indexForDel = findPosition(listForDel, name)
    if indexForDel < len(listForDel) and listForDel[indexForDel]["name"] == name:
        del listForDel[indexForDel]
        return True
    else:
        return False

def updateElement(listForUpdate, name, newElem=None):
    indexForUpdate = findPosition(listForUpdate, name)
    if indexForUpdate < len(listForUpdate) and listForUpdate[indexForUpdate]["name"] == name:
        if newElem is None:
            print("Student found! New info: ")
            newElem = getElement()

        deleteElem(listForUpdate, name)
        addElemToSortedList(listForUpdate, newElem)
        return True
    else:
        return False

def loadFromCsv(fileName, listForLoad):
    with open(fileName, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            newElem = {
                "name": row["name"],
                "phone": row["phone"],
                "age": row["age"],
                "group": row["group"]
            }
            addElemToSortedList(listForLoad, newElem)

def saveToCsv(fileName, listoForSave):
    fieldnames = ["name", "phone", "age", "group"]
    with open(fileName, "w", encoding="utf-8", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for item in listoForSave:
            writer.writerow(item)

def main():
    if len(argv) < 2:
        print("Usage: python lab2.py <file_name.csv>")
        return

    fileName = argv[1]
    try:
        loadFromCsv(fileName, globalList)
        print(f"Data loaded from {fileName}")
    except FileNotFoundError:
        print(f"File '{fileName}' not found. Starting with an empty list.")

    while True:
        chouse = input("Please enter the command [C - add new elem, D - delete elem, P - print all List, U - update element, X - exit] ")
        match chouse:
            case "C" | "c":
                newElem = getElement()
                addElemToSortedList(globalList, newElem)
            case "D" | "d":
                nameElemForDel = input("Please enter the name for delete: ")
                if deleteElem(globalList, nameElemForDel):
                    print("Element has been deleted")
                else:
                    print("Element hasn't been found")
            case "P" | "p":
                printAllList(globalList)
            case "U" | "u":
                nameElemForUpdate = input("Please enter the name to update: ")
                if updateElement(globalList, nameElemForUpdate):
                    print("Element was updated")
                else:
                    print("Element wasn't found")
            case "X" | "x":
                saveToCsv(fileName, globalList)
                print(f"Data saved to {fileName}. Exit")
                break
            case _:
                print("Wrong operation")


if __name__ == "__main__":
    main()