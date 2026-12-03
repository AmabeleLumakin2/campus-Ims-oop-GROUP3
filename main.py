# PRACTICAL 1
from base_task import AcademicTask
from student import StudentProfile
from portal import CoursePortal

print("STUDENT PROFILE")
student = StudentProfile("Alex", "123")
print(f"Student Name: {student.student_name}, ID: {student.student_id}")
student.add_points(80)
print(student.get_current_score())

try:   
    student.add_points(-50)
except ValueError:
    print("ValueError: Cannot add negative points!")

print("COURSE PORTAL")
portal = CoursePortal("Math 123")
portal.accept_submission("Alex")
portal.lock_portal()


#PRACTICAL 2








