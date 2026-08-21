import json
import tkinter as tk
from tkinter import messagebox

from isort import file

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Application")
        self.root.geometry("400x300")

        # Load quiz data from JSON file
        with open('.vscode/quiz_data.json', 'r') as file:
            self.quiz_data = json.load(file)

        # Variables to track score, current question, and total questions
        self.score = 0
        self.current_question_index = 0
        self.total_questions = len(self.quiz_data)
        
        # Variable to hold option selection
        self.selected_option = tk.StringVar()

        # UI Elements
        self.question_label = tk.Label(root, text="", wraplength=350, font=("Arial", 12, "bold"))
        self.question_label.pack(pady=20)

        self.radio_buttons = []
        for i in range(4):
            rb = tk.Radiobutton(root, text="", variable=self.selected_option, value="", font=("Arial", 10))
            rb.pack(anchor="w", padx=40, pady=2)
            self.radio_buttons.append(rb)

        self.submit_btn = tk.Button(root, text="Submit Answer", command=self.check_answer)
        self.submit_btn.pack(pady=20)

        # Display first question
        self.display_question()

    def display_question(self):
        self.selected_option.set(None)
        q_data = self.quiz_data[self.current_question_index]
        self.question_label.config(text=f"Q{self.current_question_index + 1}: {q_data['question']}")

        for i, option in enumerate(q_data['options']):
            self.radio_buttons[i].config(text=option, value=option)

    def check_answer(self):
        user_choice = self.selected_option.get()

        if not user_choice or user_choice == "None":
            messagebox.showwarning("Warning", "Please select an answer before submitting!")
            return

        correct_answer = self.quiz_data[self.current_question_index]['answer']

        if user_choice == correct_answer:
            self.score += 1
            messagebox.showinfo("Result", "Correct!")
        else:
            messagebox.showinfo("Result", f"Incorrect! The correct answer was: {correct_answer}")

        self.current_question_index += 1
        if self.current_question_index < self.total_questions:
            self.display_question()
        else:
            messagebox.showinfo("Quiz Completed", f"Finished!\nYour Score: {self.score}/{self.total_questions}")
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()