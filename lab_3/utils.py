import csv
from student import Student

class FileUtils:
    def loadFromCsv(self, fileName, studentList):
        with open(fileName, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                student = Student(
                    name=row["name"],
                    phone=row["phone"],
                    age=row["age"],
                    group=row["group"]
                )
                studentList.addElemToSortedList(student)

    def saveToCsv(self, fileName, studentList):
        fieldnames = ["name", "phone", "age", "group"]
        with open(fileName, "w", encoding="utf-8", newline="") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for student in studentList.students:
                writer.writerow({
                    "name": student.name,
                    "phone": student.phone,
                    "age": student.age,
                    "group": student.group
                })