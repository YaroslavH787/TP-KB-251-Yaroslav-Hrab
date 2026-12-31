class Student:
    def __init__(self, name, phone, age, group):
        self.name = name
        self.phone = phone
        self.age = age
        self.group = group

    def __str__(self):
        return f"Name = {self.name} | Phone = {self.phone} | Age = {self.age} | Group = {self.group}"