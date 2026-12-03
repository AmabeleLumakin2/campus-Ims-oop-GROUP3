from base_task import AcademicTask

class Essay(AcademicTask):
    def __init__(self, title, max_points, minimum_words):
        super().__init__(title, max_points)
        self.__minimum_words = minimum_words
        self.__submitted_word_count = 0

    def submit_work(self, word_count):
        if word_count < 0:
            raise ValueError("Word count cannot be negative.")
        self.__submitted_word_count = word_count
        print(f"Essay submitted: {self.title}")

    def grade_work(self):
        self.is_graded = True
        if self.__submitted_word_count >= self.__minimum_words:
            return self.max_points
        else:
            return self.max_points - (self.max_points * 0.20)

    def get_details(self):
        print(f"[ESSAY] {self.title} - Max Points: {self.max_points}")


if __name__ == "__main__":
    student = StudentProfile("Alice Smith", "S1001")
    my_essay = Essay("Python Inheritance", 100, 500)
    my_essay.get_details()
    my_essay.submit_work(550)
    points = my_essay.grade_work()
    student.add_points(points)
    print(f"Student: {student.student_name}")
    print(f"Current Score: {student.get_current_score()} points")
