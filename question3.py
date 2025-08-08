class Student:
    def __init__(self, name, student_id, grades = {'subject': 'marks'}):
        self.name = name
        self.student_id = student_id
        self.grades = grades
    def add_grade(self, grade):
        subject = grade['subject']
        marks = grade['marks']
