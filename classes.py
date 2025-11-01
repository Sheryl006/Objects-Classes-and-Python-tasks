#a. Class person
class Person:
    def __init__(self, name, gender, mobile):
        self.name = name
        self.gender = gender
        self.mobile = mobile

#b. Class department
class Department:
    def __init__(self, dept_name, faculty, description):
        self.dept_name = dept_name
        self.faculty = faculty
        self.description = description

#c. Class student which inherits from both person and department
class Student(Person, Department):
    def __init__(self, name, gender, mobile, dept_name, faculty, description):
        Person.__init__(self, name, gender, mobile)
        Department.__init__(self, dept_name, faculty, description)
        self.course_work = 0
        self.exam_mark = 0
        self. total = 0
        self.grade = ""

#c. i) The class student defines a method that allows user to enter reg number,student course and duration of the course
    def getCourseDetails(self):
        self.reg_no = input("Enter registration number:")
        self.course = input("Enter course name:")
        self.duration = input("Enter duration of the course")

#c. ii) The class defines and implements another method which captures unit name, unit code, course work mark(out of 40) and exam mark(out of 60)
    def getMarks(self):
        self.unit_name = input("Enter unit name: ")
        self.unit_code = input("Enter unit code:")
        self.course_work = int(input("Enter course work mark (out of 40):"))
        self.exam_mark = int(input("Enter exam mark (out of 60):"))
        self.total = self.course_work + self.exam_mark

#c. iii)Method to calculate and display the grade according to the table
    def studentGrade(self):
        if 70 <= self.total <= 100:
            self.grade = "First Class Honors"
        elif 60 <= self.total <=69:
            self.grade = "Second Class Honors (Upper Division)"
        elif 50 <= self.total <=59:
            self.grade = "Second Class Honors (Lower Division)"
        elif 40 <= self.total <= 49:
            self.grade = "Pass"
        else:
            self.grade = "Fail"

#c. iv)Method to display all details
    def display(self):
        print("\n STUDENT DETAILS")
        print("Reg No:", self.reg_no)
        print("Name:", self.name)
        print("Gender:", self.gender)
        print("Mobile:", self.mobile)
        print("Deparrment:", self.dept_name)
        print("Faculty:", self.faculty)
        print("Description:", self.description)
        print("Course:", self.course)
        print("Duration:", self.duration)
        print("Unit Name:", self.unit_name)
        print("Unit Code:", self.unit_code)
        print("Course Work Mark:", self.course_work)
        print("Exam Mark:", self.exam_mark)
        print("Total Marks:", self.total)
        print("Grade", self.grade)

#d. Implement driver code that invokes all the above methods appropriately
#Create student object
student1 = Student("John Mwangi","Male", "0732768001","Computer Science","Faculty of Computing",
                   "Deals with programming and system design")

#invoke methods
student1.getCourseDetails()
student1.getMarks()
student1.studentGrade()
student1.display()
