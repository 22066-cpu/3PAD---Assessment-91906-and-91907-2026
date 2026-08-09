
import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from PIL import Image, ImageTk



class Page(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        
        image_path = Path(__file__).parent / "background.jpg"

        image = Image.open(image_path)
        image = image.resize((1049, 687))
        

        self.bg_image = ImageTk.PhotoImage(image)
    
        self.background = tk.Label(self,image=self.bg_image) 
        self.background.place(x=0,y=0,relwidth=1,relheight=1)

        self.background.lower()






