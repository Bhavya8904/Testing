class Student:
    
    school_name:None
    School_address:None

    def __init__(self,student_rollno,student_name,student_mailid,student_percentage):
            self.student_rollno=None    
            self.student_name=None    
            self.student_mailid=None
            self.student_percentage=None


    def printStudentDetails(self):
                    print("Student rollno:",self.student_rollno)
                    print("Student Name:",self.school_name)
                    print("Student Mail ID:",self.student_mailid)
                    print("Student Percentage:",self.student_percentage)
                    print("======================================")

#creating student details 