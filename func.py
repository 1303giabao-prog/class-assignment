import os

class StudentManager:
    def __init__(self, filename="data.txt"):
        self.filename = filename
        self.students = self.load_data()

    class Student:
        def __init__(self, student_id, first_name, last_name, gpa, semester):
            self.student_id = student_id
            self.first_name = first_name
            self.last_name = last_name
            self.gpa = gpa
            self.semester = semester

        def __str__(self):
            return f"{self.student_id}\t{self.first_name}\t{self.last_name}\t{self.gpa:.1f}\t{self.semester}"

    def load_data(self):
        students = []
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                for line in f:
                    parts = line.strip().split()
                    if len(parts) == 5:
                        student_id, first_name, last_name, gpa, semester = parts
                        students.append(self.Student(int(student_id), first_name, last_name, float(gpa), int(semester)))
        return students

    def save_data(self):
        with open(self.filename, "w") as f:
            for s in self.students:
               f.write(f"{s.student_id} {s.first_name} {s.last_name} {s.gpa} {s.semester}\n")
        print("Data saved successfully!")

    def add_student(self):
        print("Id:")
        student_id = int(input())

        print("First name:")
        first_name = input().strip()

        print("Last name:")
        last_name = input().strip()

        print("GPA:")
        gpa = float(input())

        print("Semester:")
        semester = int(input())

        
        if any(stu.student_id == student_id for stu in self.students):
            print("Incorrect Id. Id already exists in the system.")
            return
        elif any(stu.first_name.lower() == first_name.lower() and 
            stu.last_name.lower() == last_name.lower() 
            for stu in self.students):
            print("The student already enrolled. No action is required.")
            return


        

        
        new_student = self.Student(student_id, first_name, last_name, gpa, semester)
        self.students.append(new_student)

        print("Student Enrolled in the system")
        print(new_student)

    def search_student(self):
        while True:
            print("To search using the Id enter 1. To search using the first name and last name enter 2. Enter -1 to return to the previous menu")
            option =input()
            if option == '1':
                print("Please Enter the id of the Student: ")
                sid = int(input(""))
                found = next((stu for stu in self.students if stu.student_id == sid), None)
                print("Student Found", found if found else "Not found")
            elif option == '2':
                    print("Please enter the first name of the Student:")
                    first = input().strip().lower()

                    print("Please enter the last name of the Student:")
                    last = input().strip().lower()

                    found = next((stu for stu in self.students if stu.first_name.lower() == first and stu.last_name.lower() == last),  None)
                    if found:
                        print("Student Found", found)
                    else:
                        print("Student not found")

                    
            elif option =='-1':
                return
                
        
            


    def edit_student(self):
        while True:
            print("Enter the id of the student. Enter -1 to return to the previous menu")
            sid = int(input())
            if sid == -1:
                 return
            else:
                found = next((stu for stu in self.students if stu.student_id == sid), None)
                if found:
                    print("First name:")
                    found.first_name = input().strip()
                    print("Last name: ")
                    found.last_name = input().strip()
                    print("GPA: ")
                    found.gpa = float(input())
                    print("Semester: ")
                    found.semester = int(input())
                    print("Student's new info is", found)
                else:
                    print("Student not found")
                
               
                    
                

    def remove_student(self):
        while True:
            print("Enter id of the student that you want to remove from the students' registry. ")
            print("id:")
            sid = int(input())
            found = next((stu for stu in self.students if stu.student_id == sid), None)
            if found:
                self.students.remove(found)
                print("Student removed")
            else:
                print("Student not found")
            remove_more = input("Do you want to remove more students?y(yes)/n(no)").lower()
            if remove_more in ('no', 'n'):
                break   


            

    def print_students(self):
        for students in self.students:
            print(students)
      
            
        