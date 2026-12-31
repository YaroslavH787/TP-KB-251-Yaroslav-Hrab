from student import Student
from student_list import StudentList
from utils import FileUtils

def sample_student_list():
    s_list = StudentList()
    s_list.addElemToSortedList(Student("Bob", "0631234567", "19", "КБ-251"))
    s_list.addElemToSortedList(Student("Emma", "0631234567", "20", "КБ-251"))
    s_list.addElemToSortedList(Student("Zak", "0631234567", "18", "КБ-251"))
    return s_list

def test_findPosition():
    s_list = sample_student_list()
    assert s_list.findPosition("Alice") == 0
    assert s_list.findPosition("Bob") == 0
    assert s_list.findPosition("Jon") == 2
    assert s_list.findPosition("Zoe") == 3

def test_addElemToSortedList():
    s_list = sample_student_list()
    s_list.addElemToSortedList(Student("Jon", "0991112233", "19", "КБ-251"))
    assert len(s_list.students) == 4
    assert s_list.students[2].name == "Jon"

def test_deleteElem():
    s_list = sample_student_list()
    assert s_list.deleteElem("Emma") is True
    assert len(s_list.students) == 2
    assert s_list.deleteElem("NonExistent") is False
    assert len(s_list.students) == 2

def test_updateElement():
    s_list = sample_student_list()
    updated = Student("Adam", "0509998877", "21", "КБ-251")
    assert s_list.updateElement("Zak", updated) is True
    assert s_list.students[0].name == "Adam"
    assert s_list.students[0].phone == "0509998877"
    assert s_list.updateElement("Ghost", updated) is False

def test_save_and_load_csv(tmp_path):
    csv_file = tmp_path / "test_students.csv"
    original = sample_student_list()
    fileUtils = FileUtils()

    fileUtils.saveToCsv(csv_file, original)

    loaded = StudentList()
    fileUtils.loadFromCsv(csv_file, loaded)

    assert len(loaded.students) == len(original.students)
    assert loaded.students[0].name == "Bob"
    assert loaded.students[1].name == "Emma"
    assert loaded.students[2].name == "Zak"