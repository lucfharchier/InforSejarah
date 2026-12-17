import tkinter as tk
from tkinter import messagebox
import random

# ============================================================
# JELAJAH SEJARAH - a small Python history quiz game
# No extra packages are required. Uses Python's built-in tkinter.
# ============================================================

BG = "#eaf6ff"
DARK = "#17324d"
BLUE = "#4aa3df"
GREEN = "#4caf78"
GOLD = "#f2bd4b"
RED = "#d95d5d"
WHITE = "#ffffff"

STAGES = [
    {
        "name": "Stage 1 - Nusantara",
        "questions": [
            ("What is the largest Hindu-Buddhist kingdom in Indonesian history?",
             ["Majapahit", "Demak", "Mataram Islam"], 0),
            ("Who is traditionally associated with the oath of Palapa?",
             ["Hayam Wuruk", "Gajah Mada", "Raden Wijaya"], 1),
            ("Borobudur Temple is a Buddhist temple. In which province is it located?",
             ["East Java", "Bali", "Central Java"], 2),
        ],
    },
    {
        "name": "Stage 2 - Colonial Era",
        "questions": [
            ("Which European country first arrived in Maluku to seek spices?",
             ["Portugal", "Germany", "Russia"], 0),
            ("VOC stands for...",
             ["Very Old Company", "Vereenigde Oostindische Compagnie", "Village Organization Council"], 1),
            ("Who led the Diponegoro War?",
             ["Pattimura", "Tuanku Imam Bonjol", "Prince Diponegoro"], 2),
        ],
    },
    {
        "name": "Stage 3 - Independence",
        "questions": [
            ("When did Indonesia proclaim its independence?",
             ["17 August 1945", "20 May 1908", "10 November 1945"], 0),
            ("Who read the Proclamation of Indonesian Independence?",
             ["Mohammad Hatta", "Soekarno", "Sutan Sjahrir"], 1),
            ("Where was the Proclamation read?",
             ["Yogyakarta", "Surabaya", "Jakarta"], 2),
        ],
    },
    {
        "name": "Stage 4 - Heroes",
        "questions": [
            ("Who is known as the hero of education and founded Taman Siswa?",
             ["Ki Hajar Dewantara", "Cut Nyak Dien", "Pangeran Antasari"], 0),
            ("Which heroine came from Aceh?",
             ["R.A. Kartini", "Cut Nyak Dien", "Dewi Sartika"], 1),
            ("The Battle of Surabaya is commemorated every...",
             ["2 May", "17 August", "10 November"], 2),
        ],
    },
]


class HistoryAdventure:
    def __init__(self, root):
        self.root = root
        self.root.title("Jelajah Sejarah - Python Game")
        self.root.geometry("850x600")
        self.root.minsize(720, 520)
        self.root.configure(bg=BG)

        self.player_name = "Explorer"
        self.stage_index = 0
        self.question_index = 0
        self.lives = 3
        self.coins = 0
        self.unlocked = 1
        self.current_questions = []
        self.build_home()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def heading(self, title, subtitle=""):
        tk.Label(self.root, text=title, font=("Arial", 25, "bold"),
                 bg=BG, fg=DARK).pack(pady=(22, 5))
        if subtitle:
            tk.Label(self.root, text=subtitle, font=("Arial", 11),
                     bg=BG, fg="#456").pack(pady=(0, 12))

    def make_button(self, parent, text, command, color=BLUE, width=24):
        return tk.Button(parent, text=text, command=command,
                         font=("Arial", 12, "bold"), width=width,
                         bg=color, fg="white", activebackground=color,
                         activeforeground="white", relief="flat",
                         cursor="hand2", pady=9)

    def build_home(self):
        self.clear()
        self.heading("🐱 JELAJAH SEJARAH", "A little river-crossing adventure through Indonesian history")
        panel = tk.Frame(self.root, bg=WHITE, padx=28, pady=22,
                         highlightbackground="#c8ddeb", highlightthickness=1)
        panel.pack(pady=24)
        tk.Label(panel, text="Your explorer name:", font=("Arial", 12, "bold"),
                 bg=WHITE, fg=DARK).pack()
        name_entry = tk.Entry(panel, font=("Arial", 13), justify="center", width=25)
        name_entry.insert(0, self.player_name)
        name_entry.pack(pady=10)
        self.make_button(panel, "START ADVENTURE", lambda: self.start_from_name(name_entry.get()), GREEN).pack(pady=8)
        tk.Label(self.root, text="Answer history questions to help your cat cross the river.\n"
                 "Correct answers earn coins. Wrong answers cost one heart.",
                 font=("Arial", 12), bg=BG, fg=DARK, justify="center").pack(pady=12)
        tk.Label(self.root, text="Controls: click an answer • No internet or extra library needed",
                 font=("Arial", 10), bg=BG, fg="#567").pack(side="bottom", pady=18)

    def start_from_name(self, name):
        self.player_name = name.strip() or "Explorer"
        self.build_stages()

    def build_stages(self):
        self.clear()
        self.heading("CHOOSE YOUR JOURNEY", f"Welcome, {self.player_name}!  |  🪙 {self.coins} coins")
        wrap = tk.Frame(self.root, bg=BG)
        wrap.pack(pady=20)
        for i, stage in enumerate(STAGES):
            unlocked = i < self.unlocked
            color = GREEN if unlocked else "#9aa8b3"
            label = stage["name"] if unlocked else stage["name"] + "  🔒"
            b = self.make_button(wrap, label,
                                 lambda n=i: self.begin_stage(n) if n < self.unlocked else None,
                                 color, 30)
            b.pack(pady=9)
            if not unlocked:
                b.configure(state="disabled")
        self.make_button(self.root, "HOW TO PLAY", self.show_help, GOLD).pack(pady=8)
        self.make_button(self.root, "QUIT", self.root.destroy, RED).pack(pady=4)

    def show_help(self):
        messagebox.showinfo("How to play",
            "1. Choose an unlocked stage.\n"
            "2. Answer each history question.\n"
            "3. Correct answers earn 10 coins and move your cat forward.\n"
            "4. You have 3 hearts. A wrong answer costs one heart.\n"
            "5. Finish all questions to unlock the next stage.")

    def begin_stage(self, index):
        self.stage_index = index
        self.question_index = 0
        self.lives = 3
        self.current_questions = STAGES[index]["questions"][:]
        random.shuffle(self.current_questions)
        self.build_question()

    def build_question(self):
        self.clear()
        stage = STAGES[self.stage_index]
        self.heading(stage["name"], f"Player: {self.player_name}     ❤️ {self.lives}     🪙 {self.coins}")
        progress = self.question_index
        tk.Label(self.root, text=f"Question {progress + 1} of {len(self.current_questions)}",
                 font=("Arial", 13, "bold"), bg=BG, fg=BLUE).pack(pady=5)

        # Simple river scene: the cat advances as questions are answered.
        scene = tk.Canvas(self.root, width=680, height=145, bg="#d8f0ff",
                          highlightthickness=0)
        scene.pack(pady=10)
        scene.create_rectangle(0, 0, 680, 145, fill="#b9e3a2", outline="")
        scene.create_rectangle(0, 48, 680, 112, fill="#69bce8", outline="")
        for x in range(15, 680, 85):
            scene.create_oval(x, 73, x+45, 89, fill="#a9ddf5", outline="")
        scene.create_rectangle(0, 0, 680, 42, fill="#b9e3a2", outline="")
        for x in range(30, 680, 110):
            scene.create_oval(x, 13, x+22, 35, fill="#4caf78", outline="")
        # stepping stones and cat position
        for i in range(5):
            x = 65 + i * 135
            scene.create_oval(x, 83, x+55, 103, fill="#e8d5a5", outline="#9a8154", width=2)
        cat_x = 70 + min(progress, 3) * 135
        scene.create_text(cat_x, 65, text="🐱", font=("Arial", 25))
        scene.create_text(620, 18, text="🏁", font=("Arial", 20))

        question, options, answer = self.current_questions[self.question_index]
        card = tk.Frame(self.root, bg=WHITE, padx=22, pady=18,
                        highlightbackground="#c8ddeb", highlightthickness=1)
        card.pack(fill="x", padx=70, pady=8)
        tk.Label(card, text=question, font=("Arial", 14, "bold"),
                 bg=WHITE, fg=DARK, wraplength=640, justify="center").pack(pady=(0, 14))
        for i, option in enumerate(options):
            self.make_button(card, f"{'ABC'[i]}.  {option}",
                             lambda choice=i: self.answer_question(choice),
                             BLUE, 38).pack(pady=5)
        bottom = tk.Frame(self.root, bg=BG)
        bottom.pack(pady=10)
        self.make_button(bottom, "PAUSE / MENU", self.build_stages, GOLD, 16).pack()

    def answer_question(self, choice):
        question, options, correct = self.current_questions[self.question_index]
        if choice == correct:
            self.coins += 10
            messagebox.showinfo("Correct!", "Great answer! +10 coins. Your cat crosses to the next stone.")
        else:
            self.lives -= 1
            messagebox.showinfo("Not quite!", f"The correct answer was: {options[correct]}")
        if self.lives <= 0:
            self.build_game_over()
            return
        self.question_index += 1
        if self.question_index >= len(self.current_questions):
            self.stage_complete()
        else:
            self.build_question()

    def stage_complete(self):
        self.unlocked = max(self.unlocked, min(self.stage_index + 2, len(STAGES)))
        self.clear()
        self.heading("STAGE COMPLETE! 🎉", f"Well done, {self.player_name}!")
        tk.Label(self.root, text="🐱  Your cat made it across the river!  🏁",
                 font=("Arial", 19), bg=BG, fg=GREEN).pack(pady=25)
        tk.Label(self.root, text=f"Coins collected: {self.coins}",
                 font=("Arial", 15, "bold"), bg=BG, fg=DARK).pack(pady=8)
        if self.stage_index == len(STAGES) - 1:
            tk.Label(self.root, text="You completed every history stage!",
                     font=("Arial", 14), bg=BG, fg=DARK).pack(pady=8)
            self.make_button(self.root, "BACK TO STAGES", self.build_stages, GREEN).pack(pady=12)
        else:
            self.make_button(self.root, "NEXT STAGE", lambda: self.begin_stage(self.stage_index + 1), GREEN).pack(pady=12)
            self.make_button(self.root, "STAGE MENU", self.build_stages, BLUE).pack(pady=5)

    def build_game_over(self):
        self.clear()
        self.heading("GAME OVER", "Your explorer needs another try.")
        tk.Label(self.root, text="🐱", font=("Arial", 58), bg=BG).pack(pady=15)
        tk.Label(self.root, text=f"Final coins: {self.coins}",
                 font=("Arial", 15, "bold"), bg=BG, fg=DARK).pack(pady=8)
        self.make_button(self.root, "TRY THIS STAGE AGAIN", lambda: self.begin_stage(self.stage_index), GREEN).pack(pady=8)
        self.make_button(self.root, "BACK TO STAGES", self.build_stages, BLUE).pack(pady=5)


if __name__ == "__main__":
    window = tk.Tk()
    game = HistoryAdventure(window)
    window.mainloop()
