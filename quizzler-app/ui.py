from tkinter import *

THEME_COLOR = "#375362"
true_button_filepath = "images/true.png"
false_button_filepath = "images/false.png"



class QuizInterface:
    def __init__(self, quiz):
        self.quiz = quiz
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)

        self.canvas = Canvas(width=300, height=250, highlightthickness=0, bg="white")
        self.canvas.grid(row=1, column=0, columnspan=2, padx=20, pady=20)

        self.true_button_image = PhotoImage(file=true_button_filepath)
        self.false_button_image = PhotoImage(file=false_button_filepath)

        self.true_button = Button(image=self.true_button_image, highlightthickness=0, borderwidth=0, command=self.true_pressed)
        self.true_button.grid(column=0, row=2)

        self.false_button = Button(image=self.false_button_image, highlightthickness=0, borderwidth=0, command=self.false_pressed)
        self.false_button.grid(column=1, row=2)

        self.current_score = Label(self.window, text=f"Score: {self.quiz.score}", bg=THEME_COLOR, fg="white", font=("Arial", 15))
        self.current_score.grid(column=1, row=0)

    def display_question(self, question):
        self.canvas.create_text(150, 125, text=question, width=260, fill="black", font=("Arial", 20, "italic"))

    def game_over(self):
        self.true_button.config(state=DISABLED)
        self.false_button.config(state=DISABLED)
        self.canvas.delete("all")
        self.current_score.config(text=f"Score {self.quiz.score}")
        self.canvas.create_text(150, 125,
                                text=f"You've completed the quiz. Your final score is:{self.quiz.score}/{self.quiz.question_number} ",
                                width=260, fill="black", font=("Arial", 20, "italic"))

    def true_pressed(self):
        if self.quiz.check_answer() == "True":
            self.quiz.score += 1
        if self.quiz.still_has_questions():
             self.canvas.delete("all")
             self.display_question(self.quiz.next_question())
             self.current_score.config(text=f"Score {self.quiz.score}")
        else:
            self.game_over()

    def false_pressed(self):
        if self.quiz.check_answer() == "False":
            self.quiz.score += 1
        if self.quiz.still_has_questions():
             self.canvas.delete("all")
             self.display_question(self.quiz.next_question())
             self.current_score.config(text=f"Score {self.quiz.score}")
        else:
            self.game_over()

