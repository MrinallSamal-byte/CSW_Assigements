class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.__marks = 0
    
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")
    
    def get_marks(self):
        return self.__marks
    
    def calculate_grade(self):
        marks = self.__marks
        if marks >= 90:
            return 'A'
        elif marks >= 80:
            return 'B'
        elif marks >= 70:
            return 'C'
        elif marks >= 60:
            return 'D'
        elif marks >= 50:
            return 'E'
        else:
            return 'F'
    
    def show_details(self):
        print(f"Name: {self.name}, Roll: {self.roll_no}, Marks: {self.__marks}, Grade: {self.calculate_grade()}")

s1 = Student("Alice", "101")
s1.set_marks(85)
s1.show_details()

s2 = Student("Bob", "102")
s2.set_marks(72)
s2.show_details()
