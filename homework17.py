from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, first_name, last_name, age):
        self.first_name=first_name
        self.last_name=last_name
        self.age=age

    
    def show_info(self):
        print(f"Name: {self.first_name}; surname: {self.last_name}; age: {self.age}")
        print("=="*20)

    @abstractmethod
    def get_role(self):
        pass
    @abstractmethod
    def daily_activity(self):
        pass



class Student(Person):
    def __init__(self, first_name, last_name, age, group, admission_year, ):
        super().__init__(first_name, last_name, age)
        self.group=group
        self.admission_year=admission_year
        self.grades=[]


    def get_average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades)/len(self.grades)
    
    def show_average_grade(self):
        print(f"Average grade of student: {self.get_average_grade()}")
        print("=="*20)

    def show_info(self):
        super().show_info()
        print(f"Group: {self.group}; admission year: {self.admission_year}")
        print("=="*20)

    def get_role(self):
        return "student"

    
    def daily_activity(self):
        print(f"Student {self.first_name} {self.last_name} studying...")
        print("=="*20)



class Teacher(Person):
    def __init__(self, first_name, last_name, age, groups):
        super().__init__(first_name, last_name, age)
        self.groups=groups

    def add_grade(self, student : Student, grade : int):
        student.grades.append(grade)

    def show_info(self):
        print(f"Name: {self.first_name}; surname: {self.last_name}; age: {self.age}")
        print("=="*20)

    def get_role(self):
        return "teacher"
    
    def daily_activity(self):
        print(f"Teacher {self.first_name} {self.last_name} preparing for the lesson...")
        print("=="*20)


stdnt=Student("Artem", "Eremey", 13, "A20", 2016)
teach=Teacher("Antonina", "Kobzar", 38, ["B20", "A20"])

teach.add_grade(stdnt, 90)
teach.add_grade(stdnt, 50)

stdnt.show_info()
stdnt.show_average_grade()

teach.show_info()
teach.daily_activity()
