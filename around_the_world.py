import tkinter as tk
import random

class AroundTheWorld:
    def __init__(self, root):
        self.root = root
        self.root.title("🌍 Around The World")
        self.root.geometry("500x400")
        self.root.configure(bg="#FFF9E3")

        self.questions = [
            ("Which country has the Great Wall?", ["China", "India", "Japan", "Mongolia"], "China"),
            ("What is the largest continent?", ["Asia", "Africa", "Europe", "Antarctica"], "Asia"),
            ("In which country is the city of Cairo?", ["Egypt", "Morocco", "Sudan", "Libya"], "Egypt"),
            ("Which ocean is the largest?", ["Atlantic", "Indian", "Pacific", "Arctic"], "Pacific"),
            ("Where is Mount Fuji located?", ["Japan", "Korea", "China", "Nepal"], "Japan"),
        ]
        random.shuffle(self.questions)
        self.index = 0
        self.score = 0

        self.create_ui()

    def create_ui(self):
        self.title = tk.Label(self.root, text="🌍 Around The World!", font=("Arial", 20, "bold"), bg="#FFF9E3", fg="#333")
        self.title.pack(pady=20)

        self.question_label = tk.Label(self.root, text="", wraplength=450, font=("Arial", 14), bg="#FFF9E3")
        self.question_label.pack(pady=20)

        self.buttons = []
        for i in range(4):
            btn = tk.Button(self.root, text="", width=30, height=2, bg="#FFF2B2", command=lambda i=i: self.check(i))
            btn.pack(pady=5)
            self.buttons.append(btn)

        self.next_btn = tk.Button(self.root, text="Next", bg="#FFC75F", fg="white", command=self.next_q, state=tk.DISABLED)
        self.next_btn.pack(pady=10)

        self.score_label = tk.Label(self.root, text="Score: 0", bg="#FFF9E3", font=("Arial", 12))
        self.score_label.pack()

        self.load_q()

    def load_q(self):
        q, opts, _ = self.questions[self.index]
        self.question_label.config(text=q)
        for i, o in enumerate(opts):
            self.buttons[i].config(text=o, bg="#FFF2B2", state=tk.NORMAL)
        self.next_btn.config(state=tk.DISABLED)

    def check(self, i):
        correct = self.questions[self.index][2]
        if self.buttons[i].cget("text") == correct:
            self.score += 1
            self.buttons[i].config(bg="#A1E6A1")
            self.score_label.config(text=f"Score: {self.score}")
        else:
            self.buttons[i].config(bg="#FF9B9B")
        for b in self.buttons:
            b.config(state=tk.DISABLED)
        self.next_btn.config(state=tk.NORMAL)

    def next_q(self):
        self.index += 1
        if self.index < len(self.questions):
            self.load_q()
        else:
            self.result()

    def result(self):
        for w in self.root.winfo_children():
            w.destroy()
        tk.Label(self.root, text=f"🏁 Finished!\nScore: {self.score}/{len(self.questions)}",
                 font=("Arial", 18, "bold"), bg="#FFF9E3").pack(pady=50)
        tk.Button(self.root, text="Play Again", command=self.restart, bg="#FFC75F", fg="white").pack(pady=10)
        tk.Button(self.root, text="Exit", command=self.root.quit, bg="#FF7070", fg="white").pack()

    def restart(self):
        for w in self.root.winfo_children():
            w.destroy()
        self.__init__(self.root)

if __name__ == "__main__":
    root = tk.Tk()
    AroundTheWorld(root)
    root.mainloop()
