
# pages.py
# Defines the base Page class that every screen in the app (Welcome_Screen,
# LoginPage, MainMenu, GamePage, WorldLeaderboard, etc.) inherits from.
# Putting the shared setup here means each individual page doesn't have to
# repeat the same background-image code.

import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from PIL import Image, ImageTk



# Page is a tk.Frame with a full-window space background image already
# added. The whole app uses a multi-frame architecture (all pages are
# created once in Main.py and stacked on top of each other), so this class
# is what every page class extends to get its background for free.
class Page(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        # reference back to the Application, so pages can call show_frame() etc.
        self.controller = controller

        
        image_path = Path(__file__).parent / "background.jpg"

        image = Image.open(image_path)
        # match the app's fixed window size
        image = image.resize((1049, 687))
        

        self.bg_image = ImageTk.PhotoImage(image)
    
        self.background = tk.Label(self,image=self.bg_image) 
        # stretch to fill the whole page
        self.background.place(x=0,y=0,relwidth=1,relheight=1)

        # push the background behind every other widget added later
        self.background.lower()






