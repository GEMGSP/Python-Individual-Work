class student:
    def __init__(self, name, score):
        self.name = name
        self.score = score
class Gradebook:
    def __init__(self):
        self.students = []

    def add_student(self, name, score):
        new_student = student(name, score)
        self.students.append(new_student)

    def get_average_score(self):
        if not self.students:
            return 0
        total_score = sum(student.score for student in self.students)
        return total_score / len(self.students)

    def get_student_scores(self):
        return {student.name: student.score for student in self.students} 

S1 = student("Alice", 90)
S2 = student("Bob", 80)
gradebook = Gradebook()
gradebook.add_student(S1.name, S1.score)
gradebook.add_student(S2.name, S2.score)
print("Average Score:", gradebook.get_average_score()) 