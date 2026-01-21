class QuizBrain:

    def __init__(self, questions_list):
        self.question_number = 0
        self.questions_list = questions_list
        self.user_score = 0

    def next_question(self):
        current_question = self.questions_list[self.question_number]
        self.question_number += 1
        answer = input(f"Q.{self.question_number}: {current_question.text} (True/False): ")
        if answer.lower() == current_question.answer.lower():
            self.user_score += 1

    def still_has_questions(self):
         return self.question_number < len(self.questions_list)

    def print_score(self):
        print(f"Your score is: {self.user_score}/{self.question_number}.")
