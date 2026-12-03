class BatchGrader:
    def process_grades(self, assignment_list, student_profile):
        for assignment in assignment_list:
            print(f"Grading...")
            assignment.get_details()

            score = assignment.grade_work()
            student_profile.add_points(score)

        print(f"Final Grade Processed! Total Score: {student_profile.get_current_score()}")