from sys import argv
from student import Student
from student_list import StudentList
from utils import FileUtils

def getElement():
    name = input("Please enter the name: ")
    phone = input("Please enter the phone: ")
    age = input("Please enter the age: ")
    group = input("Please enter the group: ")
    return Student(name, phone, age, group)

def main():
    if len(argv) < 2:
        print("Usage: python lab_3.py <file_name.csv>")
        return

    fileName = argv[1]
    studentList = StudentList()
    fileUtils = FileUtils()

    try:
        fileUtils.loadFromCsv(fileName, studentList)
        print(f"Data loaded from {fileName}")
    except FileNotFoundError:
        print(f"File '{fileName}' not found. Starting with an empty list.")

    while True:
        chouse = input("Please enter the command [C - add new elem, D - delete elem, P - print all List, U - update element, X - exit] ")
        match chouse:
            case "C" | "c":
                newStudent = getElement()
                studentList.addElemToSortedList(newStudent)
            case "D" | "d":
                nameElemForDel = input("Please enter the name for delete: ")
                if studentList.deleteElem(nameElemForDel):
                    print("Element has been deleted")
                else:
                    print("Element hasn't been found")
            case "P" | "p":
                studentList.printAllList()
            case "U" | "u":
                nameElemForUpdate = input("Please enter the name to update: ")
                pos = studentList.findPosition(nameElemForUpdate)
                if pos < len(studentList.students) and studentList.students[pos].name == nameElemForUpdate:
                    print("Student found! New info: ")
                    newStudent = getElement()
                    studentList.updateElement(nameElemForUpdate, newStudent)
                    print("Element was updated")
                else:
                    print("Element wasn't found")
            case "X" | "x":
                fileUtils.saveToCsv(fileName, studentList)
                print(f"Data saved to {fileName}. Exit")
                break
            case _:
                print("Wrong operation")

if __name__ == "__main__":
    main()