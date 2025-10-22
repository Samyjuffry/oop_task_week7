class Student:
    def __init__(self, name, grades=None):
        self.name = name
        if grades is None:
            self.__grades = []
        else:
            self.__grades = grades
    
    def add_grade(self, subject, score):
        self.__grades.append((subject, score))
        print(f"Added a score of {score} for subject '{subject}' to {self.name}'s report.")

    def calculate_average(self):
        if not self.__grades:
            print(f"No grades available for {self.name}.")
            return 0
        total_score = sum(score for subject, score in self.__grades)
        average = total_score / len(self.__grades)
        print(f"{self.name}'s GPA is {average}.")

    def get_info(self):
        print(f"Student Name: {self.name}")
        print("GPA:")
        self.calculate_average()

student1 = Student("Samy", [("AlgoProg", 95)])
student1.add_grade("HCI", 90)
student1.calculate_average()
student1.get_info()
