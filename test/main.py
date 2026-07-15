from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.gametext import RPSGame
import tkinter as tk

def main():
    print("Welcome to the RPS Game!")
    root = tk.Tk()
    game = RPSGame(root)
    root.mainloop()

if __name__ == "__main__":
    main() 