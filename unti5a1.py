# Example solution: class and object
class Student:
    def greet(self):
        print("Hello from", self.name)


student = Student()
student.name = "priya"
student.age = 18
print(student.name, student.age)
student.greet()
