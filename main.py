# PRACTICAL 1
from base_task import AcademicTask
from student import StudentProfile
from portal import CoursePortal

print("\n=== STUDENT PROFILE ===")
student = StudentProfile("Alex", "0123")
print(f"Student Name: {student.student_name}, ID: {student.student_id}")
student.add_points(80)
print(student.get_current_score())

try:   
    student.add_points(-50)
except ValueError:
    print("ValueError: Cannot add negative points!")

print("\n=== COURSE PORTAL ===")
portal = CoursePortal("Math 123")
portal.accept_submission("Alex")
portal.lock_portal()
try:
    portal.accept_submission("Alex")
except ValueError:
    print("ValueError: Deadline has passed. Submission rejected.")

#PRACTICAL 2
from student import StudentProfile
from portal import CoursePortal
from quiz_task import Quiz
from essay_task import Essay
from auto_grader import BatchGrader


print("\n=== FINALS WEEK ===")

student = StudentProfile("Sofia Roda", "0118")
print(f"Student Name: {student.student_name}, ID: {student.student_id}")

portal = CoursePortal("ComputerScience 118")
portal.accept_submission(student.student_name)

quiz1 = Quiz("CS Long Quiz 1", 100, 30)
quiz1.submit_work(30)

quiz2 = Quiz("CS Long Quiz 2", 100, 50)
quiz2.submit_work(45)

essay1 = Essay("Cs Essay 1", 100, 500)
essay1.submit_work(600)

essay2 = Essay("Cs Essay 2", 100,400)
essay2.submit_work(250)

mixed_assignments = [quiz1, quiz2, essay1, essay2]
grader = BatchGrader()
grader.process_grades(mixed_assignments, student)
