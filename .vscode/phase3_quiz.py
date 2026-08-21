import sqlite3
import tkinter as tk
from tkinter import messagebox

# Global database connection reference for cleanup handling
db_conn = None


class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Application")
        self.root.geometry("400x300")

        self.score = 0
        self.current_q = 0

        # Sample quiz dataset
        self.questions = [
            {
                "question": "What is the correct file extension for Python files?",
                "options": [".pt", ".pyt", ".py", ".p"],
                "answer": ".py",
            },
            {
                "question": "Which keyword is used to create a function in Python?",
                "options": ["function", "def", "fun", "create"],
                "answer": "def",
            },
        ]

        self.setup_ui()

    def setup_ui(self):
        """Constructs the GUI widgets efficiently."""
        self.question_label = tk.Label(
            self.root,
            text="",
            wraplength=350,
            font=("Arial", 12, "bold"),
            pady=20,
        )
        self.question_label.pack()

        self.option_buttons = []
        for i in range(4):
            btn = tk.Button(
                self.root,
                text="",
                width=25,
                font=("Arial", 10),
                command=lambda idx=i: self.check_answer(idx),
            )
            btn.pack(pady=5)
            self.option_buttons.append(btn)

        self.display_question()

    def display_question(self):
        """Loads current question data into UI elements."""
        q_data = self.questions[self.current_q]
        self.question_label.config(
            text=f"Q{self.current_q + 1}: {q_data['question']}"
        )
        for i, option in enumerate(q_data["options"]):
            self.option_buttons[i].config(text=option)

    def check_answer(self, selected_index):
        """Evaluates user choice and moves to next question."""
        selected_text = self.questions[self.current_q]["options"][
            selected_index
        ]
        correct_text = self.questions[self.current_q]["answer"]

        if selected_text == correct_text:
            self.score += 1

        self.current_q += 1
        if self.current_q < len(self.questions):
            self.display_question()
        else:
            messagebox.showinfo(
                "Quiz Completed",
                f"Your final score: {self.score}/{len(self.questions)}",
            )
            self.root.destroy()


def cleanup():
    """Handles resources clean up such as closing database connections upon exit."""
    global db_conn
    if db_conn:
        try:
            db_conn.close()
            print("Database connection successfully closed.")
        except Exception as e:
            print(f"Error during database cleanup: {e}")


def run_app():
    """Instantiates the main GUI app and starts the loop."""
    global db_conn

    # Optional DB connection setup
    db_conn = sqlite3.connect(":memory:")

    root = tk.Tk()
    app = QuizApp(root)

    # Attach cleanup function to window close event (X button)
    root.protocol(
        "WM_DELETE_WINDOW", lambda: [cleanup(), root.destroy()]
    )

    # Run the GUI event loop
    root.mainloop()


if __name__ == "__main__":
    run_app()