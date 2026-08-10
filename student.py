class Student:
    def __init__(self, id, name, program, courses):
        #student id eka privet kala 
        self.__id = id
        self.name = name
        self.program = program
        self.courses = courses
        self.marks = {}

    def getDetails(self):
        return self.__id, self.name, self.program, self.courses

    def showStudentName(self):
        return self.name

    def showStudentId(self):
        return self.__id

    def showDegreeProgram(self):
        return self.program

    def showRegisteredCourses(self):
        return self.courses

    def addCourse(self, course):
        self.courses.append(course)

    def assign_marks(self, course, score):
        #Dictionary type (key value)
        self.marks[course] = score

    def calculate_average(self):
        
        return sum(self.marks.values()) / len(self.marks)

    def calculate_gpa(self):
        total_points = 0
        total_units = 0
        
        for course, score in self.marks.items():
            if score >= 80:
                points = 4.0
            elif score >= 70:
                points = 3.0
            elif score >= 60:
                points = 2.0
            elif score >= 50:
                points = 1.0
            else:
                points = 0.0
            
            total_points += points * course.credit_value
            total_units += course.credit_value
        
        return total_points / total_units if total_units > 0 else 0.0
