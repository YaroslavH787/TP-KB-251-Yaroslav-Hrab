from lab_2 import (
    findPosition,
    addElemToSortedList,
    deleteElem,
    updateElement,
    loadFromCsv,
    saveToCsv
)

def sample_list():
    return [
        {"name": "Bob", "phone": "0631234567", "age": "19", "group": "КБ-251"},
        {"name": "Emma", "phone": "0631234567", "age": "20", "group": "КБ-251"},
        {"name": "Zak", "phone": "0631234567", "age": "18", "group": "КБ-251"},
    ]

def test_findPosition():
    students = sample_list()
    assert findPosition(students, "Alice") == 0
    assert findPosition(students, "Bob") == 0
    assert findPosition(students, "Jon") == 2
    assert findPosition(students, "Zoe") == 3

def test_addElemToSortedList():
    students = sample_list()
    new_student = {"name": "Jon", "phone": "0991112233", "age": "19", "group": "КБ-251"}
    addElemToSortedList(students, new_student)
    assert len(students) == 4
    assert students[2]["name"] == "Jon"

def test_deleteElem():
    students = sample_list()
    assert deleteElem(students, "Emma") is True
    assert len(students) == 2
    assert deleteElem(students, "NonExistent") is False
    assert len(students) == 2

def test_updateElement():
    students = sample_list()
    updated = {"name": "Adam", "phone": "0509998877", "age": "21", "group": "КБ-251"}
    assert updateElement(students, "Zak", updated) is True
    assert students[0]["name"] == "Adam"
    assert students[0]["phone"] == "0509998877"
    assert updateElement(students, "Ghost", updated) is False

def test_save_and_load_csv(tmp_path):
    csv_file = tmp_path / "test_students.csv"
    original = sample_list()

    saveToCsv(csv_file, original)

    loaded = []
    loadFromCsv(csv_file, loaded)

    assert loaded == original