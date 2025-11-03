import requests
import html
import random
import tkinter as tk
from tkinter import messagebox

API_URL = "https://opentdb.com/api.php?amount=1&type=multiple&category=18"  
# ganti category sesuai tema (18 = komputer)

MAX_ATTEMPTS = 3  # jumlah salah maksimum per soal

class EndlessQuizGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Kuis Trivia Tanpa Habis")
        self.root.geometry("650x450")

        self.question_label = tk.Label(root, text="", wraplength=600, justify="left", font=("Arial", 14))
        self.question_label.pack(pady=20)

        self.buttons = []
        for i in range(4):
            btn = tk.Button(root, text="", width=60, anchor="w", command=lambda idx=i: self.check_answer(idx))
            btn.pack(pady=5)
            self.buttons.append(btn)

        self.status_label = tk.Label(root, text="", font=("Arial", 12))
        self.status_label.pack(pady=10)

        self.score = 0
        self.attempts = 0
        self.correct_answer = ""
        self.options = []

        self.load_question()

    def load_question(self):
        try:
            resp = requests.get(API_URL)
            data = resp.json()
            if data["response_code"] != 0:
                messagebox.showerror("Error", "Gagal mengambil soal dari API.")
                self.root.destroy()
                return

            soal = data["results"][0]
            qtext = html.unescape(soal["question"])
            self.correct_answer = html.unescape(soal["correct_answer"])
            incorrects = [html.unescape(opt) for opt in soal["incorrect_answers"]]
            self.options = incorrects + [self.correct_answer]
            random.shuffle(self.options)

            self.question_label.config(text=f"{qtext}")
            for i, opt in enumerate(self.options):
                self.buttons[i].config(text=opt)

            self.attempts = 0
            self.update_status()
        except Exception as e:
            messagebox.showerror("Error", f"Tidak bisa ambil soal.\n{e}")
            self.root.destroy()

    def check_answer(self, idx):
        if self.options[idx] == self.correct_answer:
            self.score += 1
            messagebox.showinfo("Benar!", "Jawaban Anda benar!")
            self.load_question()
        else:
            self.attempts += 1
            if self.attempts >= MAX_ATTEMPTS:
                messagebox.showwarning("Salah!", f"Kesempatan habis!\nJawaban benar: {self.correct_answer}")
                self.load_question()
            else:
                messagebox.showwarning("Salah!", f"Jawaban salah. Coba lagi. ({self.attempts}/{MAX_ATTEMPTS})")
        self.update_status()

    def update_status(self):
        self.status_label.config(text=f"Skor: {self.score} | Kesalahan soal ini: {self.attempts}/{MAX_ATTEMPTS}")


if __name__ == "__main__":
    root = tk.Tk()
    app = EndlessQuizGame(root)
    root.mainloop()
