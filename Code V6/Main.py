import tkinter as tk
from tkinter import messagebox
from menu_pages import *
from game_pages import *
from leaderboard_pages import *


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
        for F in (Welcome_Screen,LoginPage, SignupPage, MainMenu,LevelSelect,GamePage,ResultsPage,WorldLeaderboard,PersonalLeaderboard):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(Welcome_Screen)

    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()






if __name__ == "__main__":
    app = Application()
    app.mainloop()