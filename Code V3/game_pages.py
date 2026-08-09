import tkinter as tk
from pages import Page
from tkinter import messagebox
from pathlib import Path
from PIL import Image, ImageTk


class LevelSelect(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        img_level1 = Image.open(Path(__file__).parent / "multiplication.JPG").resize((205, 232))
        self.level1_image = ImageTk.PhotoImage(img_level1)

        img_level2 = Image.open(Path(__file__).parent / "algebra.png").resize((191, 255))
        self.level2_image = ImageTk.PhotoImage(img_level2)

        img_level3 = Image.open(Path(__file__).parent / "order_of_opps.png").resize((205, 233))
        self.level3_image = ImageTk.PhotoImage(img_level3)
        
        # Image for back button (80x60)
        img_back_btn = Image.open(Path(__file__).parent / "back_button1.png").resize((80, 60))
        self.back_btn = ImageTk.PhotoImage(img_back_btn)
        
        # Image for the Buttons (460x70)
        img_btn = Image.open(Path(__file__).parent / "button_background.png").resize((460, 70))
        self.bg_btn = ImageTk.PhotoImage(img_btn)

        img_rd_unselected = Image.open(Path(__file__).parent / "radio_button_unselected.png").resize((292, 79))
        self.rd_unselected = ImageTk.PhotoImage(img_rd_unselected)

        img_rd_selected = Image.open(Path(__file__).parent / "radio_button_selected.png").resize((292, 79))
        self.rd_selected = ImageTk.PhotoImage(img_rd_selected)

        # Image for the "Flow Computing" label (790x100)
        img_title = Image.open(Path(__file__).parent / "background.jpg").resize((790, 100))
        self.bg_title = ImageTk.PhotoImage(img_title)   
        
        tk.Label(self, text="Flow ", font=("Orbitron", 55,"bold"),fg="#db4a2b",image=self.bg_title,compound="center").place(x=129.5, y=19.6, width=300, height=100)
        tk.Label(self, text="Computing", font=("Orbitron", 55,"bold"),fg="white",image=self.bg_title,compound="center").place(x=370, y=19.6, width=500, height=100)


        tk.Label(self, text="Select a Level",font=("Orbitron", 25,"bold"),fg="#dfe3e8",image=self.bg_title,compound="center").place(x=399.5, y=130, width=300, height=53.1)
        self.level_topic = tk.Label(
            self,
            text="Multiplication",
            font=("Orbitron", 25, "bold"),fg="#db4a2b",image=self.bg_title,compound="center")
        self.level_topic.place(x=524.5, y=187.5, width=400, height=76.6)

        self.level_image = tk.Label(self, image=self.level1_image, borderwidth=0)
        self.level_image.place(x=630, y=284.8)
        
        self.level = 1

        self.level_buttons = []

        self.level1_btn = tk.Button(
            self,
            text="Level 1",
            image=self.rd_selected,
            compound="center",fg="#dfe3e8",
            font=("Orbitron", 30),
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.select_level(1)
        )
        self.level1_btn.place(x=185.7, y=201.8, width=289.4, height=76.6)


        self.level2_btn = tk.Button(
            self,
            text="Level 2",
            image=self.rd_unselected,
            compound="center",
            font=("Orbitron", 30),fg="#dfe3e8",
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.select_level(2)
        )
        self.level2_btn.place(x=185.7, y=313.1, width=289.4, height=76.6)


        self.level3_btn = tk.Button(
            self,
            text="Level 3",
            image=self.rd_unselected,
            compound="center",fg="#dfe3e8",
            font=("Orbitron", 30),
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.select_level(3)
        )
        self.level3_btn.place(x=185.7, y=424.7, width=289.4, height=76.6)

            
        tk.Button(self,text="Start!",font=("Orbitron", 20,),command=self.start_game,fg="#db4a2b",image=self.bg_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,).place(x=294.5, y=560, width=460, height=70)

        tk.Button(
            self,
            image=self.back_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,
            command=self.back).place(x=30, y=35, width=80, height=60)
        
    def select_level(self, level):
        self.level = level

        # Reset all buttons to unselected
        self.level1_btn.config(image=self.rd_unselected)
        self.level2_btn.config(image=self.rd_unselected)
        self.level3_btn.config(image=self.rd_unselected)

        # Set selected button
        if level == 1:
            self.level1_btn.config(image=self.rd_selected)
            self.level_topic.config(text="Multiplication")
            self.level_image.config(image=self.level1_image)
        elif level == 2:
            self.level2_btn.config(image=self.rd_selected)
            self.level_topic.config(text="Algebra")
            self.level_image.config(image=self.level2_image)
        elif level == 3:
            self.level3_btn.config(image=self.rd_selected)
            self.level_topic.config(text="Order of Operations")
            self.level_image.config(image=self.level3_image)

        






        
    def start_game(self):
        selected_level = self.level
        print("Selected level:", selected_level)

        # Go to the game page
        self.controller.show_frame(GamePage)

    def back(self):
        from menu_pages import MainMenu
        self.controller.show_frame(MainMenu)


class GamePage(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        tk.Label(self, text="Game Page").pack()