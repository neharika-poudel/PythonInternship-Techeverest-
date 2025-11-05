class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

students = [
    Student("Neha", [85, 90, 88]),
    Student("Riya", [78, 82, 80])
]

for s in students:
    print(f"{s.name}: Average = {s.average():.2f}")
