import tkinter as tk
from PIL import Image, ImageTk, ImageOps
import random

# Cyberpunk Colors
BG_COLOR = "#000000"  # Pure black to blend seamlessly with inverted images
FG_COLOR = "#00F0FF"  # Neon Cyan
ACCENT_PINK = "#FF007F" # Hot Pink
ACCENT_YELLOW = "#FCEE0A" # Cyber Yellow
FONT_MAIN = ("Courier New", 12, "bold")
FONT_TITLE = ("Courier New", 20, "bold")
FONT_SCORE = ("Courier New", 14, "bold")

class RPSGame:
    def __init__(self, root):
        self.root = root
        self.root.title("spsMtT-r11 : VERSUS MODE")
        self.root.geometry("800x600")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_COLOR)
        import os
        icon_path = os.path.join(os.path.dirname(__file__), 'game_icon.ico')
        if os.path.exists(icon_path):
            self.root.iconbitmap(icon_path)
        
        self.score_user = 0
        self.score_comp = 0
        self.is_animating = False
        
        # Load and invert images for dark theme
        self.load_images()
        
        self.title_label = tk.Label(root, text=">> SYSTEM CONFLICT DETECTED <<", font=FONT_TITLE, bg=BG_COLOR, fg=ACCENT_YELLOW)
        self.title_label.pack(pady=10)
        
        self.result_label = tk.Label(root, text="AWAITING INPUT (FIRST TO 3)", font=FONT_SCORE, bg=BG_COLOR, fg=ACCENT_PINK)
        self.result_label.pack(pady=5)
        
        # Split bases
        self.battle_frame = tk.Frame(root, bg=BG_COLOR)
        self.battle_frame.pack(pady=20, fill=tk.X, padx=20)
        
        # Left Base (USER)
        self.user_frame = tk.Frame(self.battle_frame, bg=BG_COLOR, highlightbackground=FG_COLOR, highlightthickness=2)
        self.user_frame.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=20, pady=10)
        
        self.user_title = tk.Label(self.user_frame, text="[ USER BASE ]", font=FONT_SCORE, bg=BG_COLOR, fg=FG_COLOR)
        self.user_title.pack(pady=10)
        
        self.user_score_lbl = tk.Label(self.user_frame, text="SCORE: 0", font=FONT_MAIN, bg=BG_COLOR, fg="#FFFFFF")
        self.user_score_lbl.pack(pady=5)
        
        self.user_display = tk.Label(self.user_frame, image=self.img_question, bg=BG_COLOR)
        self.user_display.pack(pady=20)
        
        # Right Base (SYSTEM)
        self.sys_frame = tk.Frame(self.battle_frame, bg=BG_COLOR, highlightbackground=ACCENT_PINK, highlightthickness=2)
        self.sys_frame.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH, padx=20, pady=10)
        
        self.sys_title = tk.Label(self.sys_frame, text="[ SYSTEM BASE ]", font=FONT_SCORE, bg=BG_COLOR, fg=ACCENT_PINK)
        self.sys_title.pack(pady=10)
        
        self.sys_score_lbl = tk.Label(self.sys_frame, text="SCORE: 0", font=FONT_MAIN, bg=BG_COLOR, fg="#FFFFFF")
        self.sys_score_lbl.pack(pady=5)
        
        self.sys_display = tk.Label(self.sys_frame, image=self.img_question, bg=BG_COLOR)
        self.sys_display.pack(pady=20)
        
        # VS Label in the middle
        self.vs_label = tk.Label(self.battle_frame, text="VS", font=("Courier New", 30, "bold"), bg=BG_COLOR, fg=ACCENT_YELLOW)
        self.vs_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # Controls Frame (Bottom)
        self.controls_frame = tk.Frame(root, bg=BG_COLOR)
        self.controls_frame.pack(pady=10)
        
        btn_config = {
            "font": FONT_MAIN, "bg": "#111111", "fg": FG_COLOR,
            "activebackground": ACCENT_PINK, "activeforeground": "#FFFFFF",
            "relief": "flat", "highlightbackground": ACCENT_PINK,
            "highlightcolor": ACCENT_PINK, "highlightthickness": 2,
            "cursor": "hand2"
        }
        
        self.stone_btn = tk.Button(self.controls_frame, image=self.img_rock_small, command=lambda: self.start_play("stone"), **btn_config)
        self.stone_btn.grid(row=0, column=0, padx=20)
        
        self.paper_btn = tk.Button(self.controls_frame, image=self.img_paper_small, command=lambda: self.start_play("paper"), **btn_config)
        self.paper_btn.grid(row=0, column=1, padx=20)
        
        self.scissors_btn = tk.Button(self.controls_frame, image=self.img_scissors_small, command=lambda: self.start_play("scissors"), **btn_config)
        self.scissors_btn.grid(row=0, column=2, padx=20)
        
        self.reset_btn = tk.Button(root, text="[ REBOOT ENCOUNTER ]", command=self.reset_game, state=tk.DISABLED, 
                                   font=FONT_SCORE, bg="#111111", fg=ACCENT_PINK, activebackground=ACCENT_YELLOW, 
                                   activeforeground=BG_COLOR, relief="flat", highlightbackground=ACCENT_YELLOW, highlightthickness=2, width=20, cursor="hand2")
        self.reset_btn.pack(pady=15)
        
        # Hover effects
        self.add_hover_effect(self.stone_btn)
        self.add_hover_effect(self.paper_btn)
        self.add_hover_effect(self.scissors_btn)

    def load_images(self):
        size_large = (150, 150)
        size_small = (80, 80)
        
        try:
            r_path = r"C:\Users\Chanida.S\.gemini\antigravity-cli\brain\2b56e360-6a40-494a-b938-cdc392456c1f\rock_icon_1784075218231.jpg"
            p_path = r"C:\Users\Chanida.S\.gemini\antigravity-cli\brain\2b56e360-6a40-494a-b938-cdc392456c1f\paper_icon_1784075225582.jpg"
            s_path = r"C:\Users\Chanida.S\.gemini\antigravity-cli\brain\2b56e360-6a40-494a-b938-cdc392456c1f\scissors_icon_1784075233167.jpg"
            
            # Open, convert to RGB, and invert (so white bg becomes black bg, black lines become white lines)
            r_img = ImageOps.invert(Image.open(r_path).convert('RGB'))
            p_img = ImageOps.invert(Image.open(p_path).convert('RGB'))
            s_img = ImageOps.invert(Image.open(s_path).convert('RGB'))
            
            # A blank image for idle state
            q_img = Image.new('RGB', size_large, color=BG_COLOR)
            
            self.img_rock = ImageTk.PhotoImage(r_img.resize(size_large, Image.Resampling.LANCZOS))
            self.img_paper = ImageTk.PhotoImage(p_img.resize(size_large, Image.Resampling.LANCZOS))
            self.img_scissors = ImageTk.PhotoImage(s_img.resize(size_large, Image.Resampling.LANCZOS))
            self.img_question = ImageTk.PhotoImage(q_img)
            
            self.img_rock_small = ImageTk.PhotoImage(r_img.resize(size_small, Image.Resampling.LANCZOS))
            self.img_paper_small = ImageTk.PhotoImage(p_img.resize(size_small, Image.Resampling.LANCZOS))
            self.img_scissors_small = ImageTk.PhotoImage(s_img.resize(size_small, Image.Resampling.LANCZOS))
            
            self.image_dict = {"stone": self.img_rock, "paper": self.img_paper, "scissors": self.img_scissors}
        except Exception as e:
            print("Error loading images:", e)
            self.image_dict = {}

    def add_hover_effect(self, btn):
        btn.bind("<Enter>", lambda e: btn.config(bg=ACCENT_PINK) if btn['state'] == tk.NORMAL else None)
        btn.bind("<Leave>", lambda e: btn.config(bg="#111111") if btn['state'] == tk.NORMAL else None)

    def set_buttons_state(self, state):
        self.stone_btn.config(state=state)
        self.paper_btn.config(state=state)
        self.scissors_btn.config(state=state)

    def start_play(self, user_choice):
        if self.is_animating: return
        self.is_animating = True
        self.set_buttons_state(tk.DISABLED)
        
        # Ensure buttons lose hover state visually
        for btn in (self.stone_btn, self.paper_btn, self.scissors_btn):
            btn.config(bg="#111111")
            
        self.result_label.config(text=">> CALCULATING OUTCOME <<", fg=FG_COLOR)
        
        # Display user choice immediately
        self.user_display.config(image=self.image_dict.get(user_choice, self.img_question))
        
        self.animate(user_choice, 0)
        
    def animate(self, user_choice, count):
        icons = [self.img_rock, self.img_paper, self.img_scissors]
        if count < 15:
            # System cycles through randomly
            self.sys_display.config(image=random.choice(icons))
            self.root.after(60, self.animate, user_choice, count + 1)
        else:
            self.play(user_choice)

    def shake_window(self, count):
        if count < 10:
            x_offset = random.choice([-10, 10])
            y_offset = random.choice([-10, 10])
            geom = self.root.geometry()
            try:
                parts = geom.split('+')
                base = parts[0]
                x = int(parts[1])
                y = int(parts[2])
                self.root.geometry(f"{base}+{x+x_offset}+{y+y_offset}")
            except:
                pass
            self.root.after(40, self.shake_window, count + 1)

    def play(self, user_choice):
        choices = ["stone", "paper", "scissors"]
        comp_choice = random.choice(choices)
        
        # Show system final choice
        self.sys_display.config(image=self.image_dict.get(comp_choice, self.img_question))
        
        if user_choice == comp_choice:
            result = ">> NEURAL TIE <<"
        elif (user_choice == "stone" and comp_choice == "scissors") or \
             (user_choice == "paper" and comp_choice == "stone") or \
             (user_choice == "scissors" and comp_choice == "paper"):
            result = ">> USER BASE WINS CYCLE <<"
            self.score_user += 1
            self.shake_window(0)
        else:
            result = ">> SYSTEM BASE WINS CYCLE <<"
            self.score_comp += 1
            self.shake_window(0)
            
        self.update_ui(result)
        
    def update_ui(self, result):
        self.user_score_lbl.config(text=f"SCORE: {self.score_user}")
        self.sys_score_lbl.config(text=f"SCORE: {self.score_comp}")
        self.result_label.config(text=result, fg=ACCENT_YELLOW)
        
        if self.score_user == 3:
            self.result_label.config(text=">> MAIN MAINFRAME HACKED! YOU WIN! <<", fg=FG_COLOR)
            self.game_over()
        elif self.score_comp == 3:
            self.result_label.config(text=">> CONNECTION TERMINATED! SYS WINS! <<", fg=ACCENT_PINK)
            self.game_over()
        else:
            self.is_animating = False
            self.set_buttons_state(tk.NORMAL)
            
    def game_over(self):
        self.is_animating = False
        self.set_buttons_state(tk.DISABLED)
        self.reset_btn.config(state=tk.NORMAL)
        
    def reset_game(self):
        self.score_user = 0
        self.score_comp = 0
        
        self.user_score_lbl.config(text="SCORE: 0")
        self.sys_score_lbl.config(text="SCORE: 0")
        
        self.user_display.config(image=self.img_question)
        self.sys_display.config(image=self.img_question)
        
        self.result_label.config(text="AWAITING INPUT (FIRST TO 3)", fg=ACCENT_PINK)
        
        self.set_buttons_state(tk.NORMAL)
        self.reset_btn.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    game = RPSGame(root)
    root.mainloop()
