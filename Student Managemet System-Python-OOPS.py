# Student Management System

from abc import ABC, abstractmethod


class StudentBase(ABC):  # Abstract parent class
    @abstractmethod
    def calculate_result(self):
        pass

class Student(StudentBase):  # Student class

    # Constructor
    def __init__(self, student_id, name, age, department, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.department = department
        self.__marks = marks  # Private attribute

    # Methods
    def display(self):
        print("-----STUDENT DETAILS-----")
        print(f"Student Id : {self.student_id}")
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Department : {self.department}")
        print(f"Marks : {self.get_marks()}")

    def calculate_average(self):
        total = sum(self.get_marks())
        avg = total / len(self.get_marks())
        return avg

    def result(self):
        avg = self.calculate_average()
        print(f"Average : {round(avg)}")

    # Abstract method implementation
    def calculate_result(self):
        if self.calculate_average() >= 40:
            print(f"Result : Pass")
        else:
            print(f"Result : Fail")

    def update_name(self, updated_name):
        self.name = updated_name

    # Encapsulation
    def get_marks(self):
        return self.__marks  # Getter method

    def set_marks(self, new_marks):  # Setter method
        for mark in new_marks:
            if mark < 0 or mark > 100:
                print("Invalid Marks !")
                break
        else:
            self.__marks = new_marks


class GraduateStudent(Student):  # Graduate student class

    # Constructor
    def __init__(
        self, student_id, name, age, department, marks, specialization, research_topic
    ):
        super().__init__(student_id, name, age, department, marks)
        self.specialization = specialization
        self.research_topic = research_topic

    # Method overriding
    def display(self):  # Polymorphism
        print("----- GRADUATE STUDENT DETAILS-----")
        print(f"Student Id : {self.student_id}")
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Department : {self.department}")
        print(f"Marks : {self.get_marks()}")
        super().result()  # Calling parent display method
        print(f"Specialization : {self.specialization}")
        print(f"Research Topic : {self.research_topic}")

    # Abstract method implementation
    def calculate_result(self):
        if self.calculate_average() >= 50:
            print(f"Result : Pass")
        else:
            print(f"Result : Fail")


# Student object
s1 = Student(101, "Sita", 22, "Computer Science", [90, 91, 93])
s1.update_name("Seetha")
s1.get_marks()
s1.set_marks([90, 96, 98])
s1.display()
s1.result()
s1.calculate_result()

# Graduate student object
g1 = GraduateStudent(
    102,
    "Priya",
    24,
    "Computer Science",
    [85, 90, 95],
    "Data Science",
    "Artificial Intelligence",
)
g1.get_marks()
g1.display()
g1.calculate_result()

# Second graduate student object
g2 = GraduateStudent(
    103,
    "Abinaya",
    22,
    "Engineering",
    [80, 90, 90],
    "Cyber Security",
    "Cryptography",
)
g2.get_marks()
g2.display()
g2.calculate_result()
