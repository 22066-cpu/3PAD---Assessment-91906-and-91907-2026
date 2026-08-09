
# Author: Ashton Silveira
# Date: 9 August 2026
# Purpose: This program provides the gameplay functionality for a maths quiz game,
# including level selection, randomly generated questions, answer checking,
# scoring, timing, error penalties, and displaying results.


# Main.py
# Entry point for the app. Sets up the main window and creates every page
# once, stacking them on top of each other so switching pages is just a
# case of raising the right one to the front (see show_frame below).

import tkinter as tk
from tkinter import messagebox
from menu_pages import *
from game_pages import *
from leaderboard_pages import *


# Application is the root window (tk.Tk) and acts as the "controller" that
# every page holds a reference to, so pages can call things like
# self.controller.show_frame(...) or read/set shared state (current_user,
# level_selected, level_name) without needing to talk to each other directly.
class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ashton's Maths Game")
        self.geometry("1049x687")
        self.resizable(False, False)

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)
        
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        self.level_selected = None  # Initialize level_selected attribute
        self.level_name = None  # Initialize level_name attribute
        self.current_user = None  # Initialize current_user attribute
        # Create every page once and store them by class in self.frames.
        # All pages are placed in the same grid cell (row 0, col 0) so they
        # overlap exactly - show_frame() just brings the right one to the top.
        for F in (Welcome_Screen,LoginPage, SignupPage, MainMenu,LevelSelect,GamePage,ResultsPage,WorldLeaderboard,PersonalLeaderboard):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(Welcome_Screen)

    # Raises the given page class's frame to the top of the stack, making
    # it the visible page. Called as self.controller.show_frame(SomePage)
    # from anywhere in the app.
    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()






if __name__ == "__main__":
    app = Application()
    app.mainloop()