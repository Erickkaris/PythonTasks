class Student:
    def __init__(self, name, student_id, grades = {'subject': 'marks'}):
        self.name = name
        self.student_id = student_id
        self.grades = grades
    def add_grade(self,subject,marks):
        self.grades[subject] = marks
    def calculate_average(self):
        self.average = sum(self.grades.values()) / len(self.grades)
        return self.average
    def get_grade(self):
        if self.average >= 80 and self.average <= 100:
            return "A"
        elif self.average >= 70 and self.average < 80:
            return "B"
        elif self.average >= 60 and self.average < 70:
            return "C"
        elif self.average >= 50 and self.average < 60:
            return "D"
        else:
            return "Fail"


student1 = Student("Nelson", 1,{'maths':67, 'english':70, 'biology':80, 'chemistry':90, 'physics':100})
print(student1.calculate_average(), student1.get_grade())

student2 = Student("Lisa", 2,{'maths':72,'english':80})
student2.add_grade('biology',20)
print(student2.calculate_average(), student2.get_grade())



