from pathlib import Path
import sys

# Ensure project root is on sys.path so top-level package `src` can be imported
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.gametext import RPSGame
import tkinter as tk

def main():
    print("Welcome to the RPS Game!")
    root = tk.Tk()
    game = RPSGame(root)
    root.mainloop()

if __name__ == "__main__":
    main() 