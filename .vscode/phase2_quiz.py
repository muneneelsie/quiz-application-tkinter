import tkinter as tk
from tkinter import messagebox


class QuizApp:

    def __init__(self, root, questions):
        self.root = root
        self.root.title("Quiz Application")
        self.root.geometry("400x300")

        self.questions = questions
        self.current_index = 0
        self.score = 0
        self.selected_option = tk.IntVar(value=-1)

        # UI Elements
        self.question_label = tk.Label(
            root, text="", wraplength=350, font=("Arial", 12)
        )
        self.question_label.pack(pady=10)

        self.radio_buttons = []
        for i in range(4):
            rb = tk.Radiobutton(
                root,
                text="",
                variable=self.selected_option,
                value=i,
                font=("Arial", 10),
            )
            rb.pack(anchor="w", padx=20)
            self.radio_buttons.append(rb)

        # Navigation Frame
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=20)

        self.next_btn = tk.Button(
            btn_frame, text="Next", command=self.next_question, width=10
        )
        self.next_btn.pack(side=tk.LEFT, padx=10)

        self.quit_btn = tk.Button(
            btn_frame, text="Quit", command=self.finish_quiz, width=10
        )
        self.quit_btn.pack(side=tk.RIGHT, padx=10)

        self.load_question()

    def load_question(self):
        """Displays the current question and updates button states."""
        qdata = self.questions[self.current_index]
        self.question_label.config(
            text=f"Q{self.current_index + 1}: {qdata['question']}"
        )

        self.selected_option.set(-1)  # Reset selection
        for i, option in enumerate(qdata["options"]):
            self.radio_buttons[i].config(text=option)

        # Disable Next button if on the last question
        if self.current_index == len(self.questions) - 1:
            self.next_btn.config(state=tk.DISABLED)
        else:
            self.next_btn.config(state=tk.NORMAL)

    def check_answer(self):
        """Step 3: Increments score if selected answer matches correct answer."""
        selected = self.selected_option.get()
        if selected == self.questions[self.current_index]["correct"]:
            self.score += 1

    def next_question(self):
        """Step 2: Handles moving to the next question."""
        self.check_answer()
        if self.current_index < len(self.questions) - 1:
            self.current_index += 1
            self.load_question()

    def finish_quiz(self):
        """Steps 4 & 5: Calculates final metrics and displays the result dialog."""
        # Check answer for the current/last question if selected
        if self.selected_option.get() != -1:
            self.check_answer()

        total = len(self.questions)
        wrong = total - self.score

        # Display result message box
        result_msg = (
            f"Quiz Completed!\n\n"
            f"Total Questions: {total}\n"
            f"Score: {self.score}\n"
            f"Correct Answers: {self.score}\n"
            f"Wrong Answers: {wrong}"
        )
        messagebox.showinfo("Quiz Results", result_msg)
        self.root.destroy()


# Sample Quiz Data Structure
sample_questions = [
    {
        "question": "What is the capital of France?",
        "options": ["London", "Berlin", "Paris", "Madrid"],
        "correct": 2,
    },
    {
        "question": "Which language is primarily used for Web Development?",
        "options": ["Python", "JavaScript", "C++", "Assembly"],
        "correct": 1,
    },
    {
        "question": "What is 5 + 7?",
        "options": ["10", "11", "12", "13"],
        "correct": 2,
    },
]

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root, sample_questions)
    root.mainloop()