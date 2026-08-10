from student import Student
from course import Course

def calculate_gpa_and_avg():

    # Course list
    course_ead = Course("SE101", "Enterprise App Development", 3)
    course_dbms = Course("SE102", "Database Management Systems", 4)
    course_dsa = Course("SE103", "Data Structures & Algorithms", 3)
    course_oop = Course("SE104", "Object Oriented Programming", 3)
    course_web = Course("SE105", "Web Development", 3)

    # Student list (names updated)
    kavya = Student("ST1001", "Kavya", "BSc in Software Engineering", [course_ead, course_dbms, course_dsa, course_oop])
    nirmal = Student("ST1002", "Nirmal", "BSc in Information Technology", [course_dbms, course_dsa, course_oop, course_web])
    dineth = Student("ST1003", "Dineth", "BSc in Software Engineering", [course_ead, course_dbms, course_dsa, course_oop])
    uvindu = Student("ST1004", "Uvindu", "BSc in Information Technology", [course_dbms, course_dsa, course_oop, course_web])
  
    # Kavya (was Avishka's marks)
    kavya.assign_marks(course_ead, 85)
    kavya.assign_marks(course_dbms, 90)
    kavya.assign_marks(course_dsa, 78)
    kavya.assign_marks(course_oop, 88)

    # Nirmal (was Uvindu's marks)
    nirmal.assign_marks(course_dbms, 92)
    nirmal.assign_marks(course_dsa, 85)
    nirmal.assign_marks(course_oop, 80)
    nirmal.assign_marks(course_web, 95)

    # Dineth (was Dhinuka's marks)
    dineth.assign_marks(course_ead, 75)
    dineth.assign_marks(course_dbms, 80)
    dineth.assign_marks(course_dsa, 70)
    dineth.assign_marks(course_oop, 85)

    # Uvindu (was Kavya's marks)
    uvindu.assign_marks(course_dbms, 88)
    uvindu.assign_marks(course_dsa, 92)
    uvindu.assign_marks(course_oop, 90)
    uvindu.assign_marks(course_web, 85)

    students = [kavya, nirmal, dineth, uvindu]

    print("Student GPA and Average:")
    print()
    for student in students:
        gpa = student.calculate_gpa()
        average = student.calculate_average()
        print(f"{student.showStudentName()}'s GPA is: {gpa:.2f} and average is: {average}")
calculate_gpa_and_avg()

