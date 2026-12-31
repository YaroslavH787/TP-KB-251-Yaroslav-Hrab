class StudentList:
    def __init__(self):
        self.students = []

    def printAllList(self):
        for student in self.students:
            print(student)

    def findPosition(self, nameForFinding):
        index = 0
        for student in self.students:
            if student.name < nameForFinding:
                index += 1
            else:
                break
        return index

    def addElemToSortedList(self, newStudent):
        positionForInsert = self.findPosition(newStudent.name)
        self.students.insert(positionForInsert, newStudent)

    def deleteElem(self, name):
        indexForDel = self.findPosition(name)
        if indexForDel < len(self.students) and self.students[indexForDel].name == name:
            del self.students[indexForDel]
            return True
        else:
            return False

    def updateElement(self, name, newStudent):
        indexForUpdate = self.findPosition(name)
        if indexForUpdate < len(self.students) and self.students[indexForUpdate].name == name:
            self.deleteElem(name)
            self.addElemToSortedList(newStudent)
            return True
        else:
            return False