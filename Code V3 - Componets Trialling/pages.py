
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





class Welcome_Screen(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        

        # Image for the "Welcome to" label (150x40)
        img_welcome = Image.open(Path(__file__).parent / "background.jpg").resize((150, 40))
        self.bg_welcome = ImageTk.PhotoImage(img_welcome)

        # Image for the "Flow Computing" label (790x100)
        img_title = Image.open(Path(__file__).parent / "background.jpg").resize((790, 100))
        self.bg_title = ImageTk.PhotoImage(img_title)

        # Image for the Buttons (460x70)
        img_btn = Image.open(Path(__file__).parent / "button_background.png").resize((460, 70))
        self.bg_btn = ImageTk.PhotoImage(img_btn)

        tk.Label(self, text="Welcome to", font=("Orbitron", 15),fg = "White",image=self.bg_welcome,compound="center").place(x=449.5, y=25, width=150, height=40)
        
        tk.Label(self, text="Flow ", font=("Orbitron", 55,"bold"),fg="#db4a2b",image=self.bg_title,compound="center").place(x=129.5, y=90, width=300, height=100)
        tk.Label(self, text="Computing", font=("Orbitron", 55,"bold"),fg="white",image=self.bg_title,compound="center").place(x=370, y=90, width=500, height=100)


        tk.Button(
        self,
        text="Login", 
        font=("Orbitron", 20),
        fg="#dfe3e8",
        image=self.bg_btn,
        compound="center",borderwidth=0, relief="flat", highlightthickness=0,
        command=lambda: controller.show_frame(LoginPage),
        ).place(x=294.5, y=290, width=460, height=70)

        tk.Button(
            self,
            text="Signup",font=("Orbitron", 20),fg="#dfe3e8",image=self.bg_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,
            command=lambda: controller.show_frame(SignupPage)
        ).place(x=294.5, y=410, width=460, height=70)

        tk.Button(self,text="Exit",font=("Orbitron", 20,),
            command=self.exit_button,fg="#dfe3e8",image=self.bg_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,
            ).place(x=294.5, y=530, width=460, height=70)
        

    def exit_button(self):
        user_choice = messagebox.askyesno(
        title="Confirm Exit", message="Are you sure you want to exit the application?"
        )
        if user_choice:
            self.controller.destroy()







class LoginPage(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
                # Image for the "Login" label (150x40)
        img_login = Image.open(Path(__file__).parent / "background.jpg").resize((190, 53))
        self.bg_login = ImageTk.PhotoImage(img_login)

        # Image for the "Flow Computing" label (790x100)
        img_title = Image.open(Path(__file__).parent / "background.jpg").resize((790, 100))
        self.bg_title = ImageTk.PhotoImage(img_title)

        # Image for the Buttons (460x70)
        img_btn = Image.open(Path(__file__).parent / "button_background.png").resize((460, 70))
        self.bg_btn = ImageTk.PhotoImage(img_btn)

        # Image for back button (80x60)
        img_back_btn = Image.open(Path(__file__).parent / "back_button1.png").resize((80, 60))
        self.back_btn = ImageTk.PhotoImage(img_back_btn)


        tk.Label(self, text="Flow ", font=("Orbitron", 55,"bold"),fg="#db4a2b",image=self.bg_title,compound="center").place(x=129.5, y=40, width=300, height=100)
        tk.Label(self, text="Computing", font=("Orbitron", 55,"bold"),fg="white",image=self.bg_title,compound="center").place(x=370, y=40, width=500, height=100)
    
        tk.Label(self, text="Login Page",font=("Orbitron", 25,"bold"),fg="#dfe3e8",image=self.bg_title,compound="center").place(x=419.5, y=180, width=210, height=53.1)

        tk.Label(self, text="Username:", font=("Orbitron", 30),fg="white",image=self.bg_title,compound="center").place(x=211.3, y=300, width=300, height=70)
        self.username = tk.Entry(self,font=("Orbitron", 30),fg="#3d3d3d")
        self.username.place(x=524.5, y=300, width=360.8, height=70)

        tk.Label(self, text="Password:",font=("Orbitron", 30),fg="#dfe3e8",image=self.bg_title,compound="center").place(x=211.3, y=400, width=300, height=70)
        self.user_pass = tk.Entry(self,font=("Orbitron", 30),fg="#3d3d3d")
        self.user_pass.place(x=524.5, y=400, width=360.8, height=70)
        
        tk.Button(self,text="Login!",font=("Orbitron", 20),fg="#dfe3e8",image=self.bg_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,command=self.login).place(x=294.5, y=550, width=460, height=70)
        
        tk.Button(
            self,
            image=self.back_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,
            command=lambda: controller.show_frame(Welcome_Screen)
        ).place(x=30, y=35, width=80, height=60)

    def login(self):
        username = self.username.get()
        password = self.user_pass.get()
        # print (username)
        # print (password)
        from pathlib import Path

        script_dir = Path(__file__).parent
        file_path = script_dir / "user_info.txt"

        with open(file_path, "r", encoding="utf-8") as file:
            users = file.readlines()

        for user in users:
            saved_username, saved_password = user.strip().split(",")

            if username == saved_username and password == saved_password:
                messagebox.showinfo("Success", "Logged in")
                
                self.username.delete(0, tk.END)
                self.user_pass.delete(0, tk.END)

                self.controller.show_frame(MainMenu)
                return

        messagebox.showinfo("Error", "Incorrect details")

        
        # if username == "admin" and password == "123":
        #     messagebox.showinfo("Success", "Logged in" )
        #     self.controller.show_frame(MainMenu)
        # else:
        #     messagebox.showinfo("Error", "Incorrect details")


class SignupPage(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

                # Image for the "Login" label (150x40)
        img_login = Image.open(Path(__file__).parent / "background.jpg").resize((190, 53))
        self.bg_login = ImageTk.PhotoImage(img_login)

        # Image for the "Flow Computing" label (790x100)
        img_title = Image.open(Path(__file__).parent / "background.jpg").resize((790, 100))
        self.bg_title = ImageTk.PhotoImage(img_title)

        # Image for the Buttons (460x70)
        img_btn = Image.open(Path(__file__).parent / "button_background.png").resize((460, 70))
        self.bg_btn = ImageTk.PhotoImage(img_btn)

        # Image for back button (80x60)
        img_back_btn = Image.open(Path(__file__).parent / "back_button1.png").resize((80, 60))
        self.back_btn = ImageTk.PhotoImage(img_back_btn)


        tk.Label(self, text="Flow ", font=("Orbitron", 55,"bold"),fg="#db4a2b",image=self.bg_title,compound="center").place(x=129.5, y=40, width=300, height=100)
        tk.Label(self, text="Computing", font=("Orbitron", 55,"bold"),fg="white",image=self.bg_title,compound="center").place(x=370, y=40, width=500, height=100)
    
        tk.Label(self, text="Signup Page",font=("Orbitron", 25,"bold"),fg="#dfe3e8",image=self.bg_title,compound="center").place(x=399.5, y=180, width=250, height=53.1)
        
        tk.Label(self, text="New Username:", font=("Orbitron", 30),fg="white",image=self.bg_title,compound="center").place(x=150, y=300, width=350, height=70)
        self.new_user = tk.Entry(self,font=("Orbitron", 30),fg="#3d3d3d")
        self.new_user.place(x=524.5, y=300, width=360.8, height=70)

        tk.Label(self, text="New Password:",font=("Orbitron", 30),fg="#dfe3e8",image=self.bg_title,compound="center").place(x=150, y=400, width=350, height=70)
        self.new_pass = tk.Entry(self,font=("Orbitron", 30),fg="#3d3d3d")
        self.new_pass.place(x=524.5, y=400, width=360.8, height=70)

        tk.Button(self,text="Signup!",font=("Orbitron", 20),fg="#dfe3e8",image=self.bg_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,command=self.signup).place(x=294.5, y=550, width=460, height=70)

        tk.Button(
            self,
            image=self.back_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,
            command=lambda: controller.show_frame(Welcome_Screen)
        ).place(x=30, y=35, width=80, height=60)

    def signup(self):
        new_username = self.new_user.get()
        new_password = self.new_pass.get()
        # print("Username:", new_username)
        # print("Password:", new_password)
        
        # Add code about limiting the length of the pass and user
        

        script_dir = Path(__file__).parent
        file_path = script_dir / "user_info.txt"

        with open(file_path, "a", encoding="utf-8") as file:
            file.write(f"{new_username},{new_password}\n")
        messagebox.showinfo("Success", "Account has been created successfully!")
        
        self.new_user.delete(0, tk.END)
        self.new_pass.delete(0, tk.END)

        self.controller.show_frame(Welcome_Screen)

class MainMenu(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        # Image for the "Welcome to" label (150x40)
        img_welcome = Image.open(Path(__file__).parent / "background.jpg").resize((150, 40))
        self.bg_welcome = ImageTk.PhotoImage(img_welcome)

        # Image for the "Flow Computing" label (790x100)
        img_title = Image.open(Path(__file__).parent / "background.jpg").resize((790, 100))
        self.bg_title = ImageTk.PhotoImage(img_title)

        # Image for the Buttons (460x70)
        img_btn = Image.open(Path(__file__).parent / "button_background.png").resize((460, 70))
        self.bg_btn = ImageTk.PhotoImage(img_btn)

        tk.Label(self, text="Welcome to", font=("Orbitron", 15),fg = "White",image=self.bg_welcome,compound="center").place(x=449.5, y=15, width=150, height=40)
        tk.Label(self, text="Flow ", font=("Orbitron", 55,"bold"),fg="#db4a2b",image=self.bg_title,compound="center").place(x=129.5, y=50, width=300, height=100)
        tk.Label(self, text="Computing", font=("Orbitron", 55,"bold"),fg="white",image=self.bg_title,compound="center").place(x=370, y=50, width=500, height=100)

        # Lets Play!
        tk.Button(self,text="Lets Play!",font=("Orbitron", 20),
        fg="#e8dfdf",image=self.bg_btn,compound="center",
        borderwidth=0,relief="flat",highlightthickness=0,
        command=lambda: controller.show_frame(LevelSelect)
        ).place(x=294.5, y=230, width=460, height=70)

        # World Leaderboard
        tk.Button(self,text="World Leaderboard",font=("Orbitron", 20),
        fg="#dfe3e8",image=self.bg_btn,compound="center",
        borderwidth=0,relief="flat",highlightthickness=0
        ).place(x=294.5, y=320, width=460, height=70)

        # Personal Leaderboard
        tk.Button(self,text="Personal Leaderboard",font=("Orbitron", 20),
        fg="#dfe3e8",image=self.bg_btn,compound="center",
        borderwidth=0,relief="flat",highlightthickness=0
        ).place(x=294.5, y=410, width=460, height=70)

        # Logout
        tk.Button(self,text="Logout",font=("Orbitron", 20),
        fg="#db4a2b",image=self.bg_btn,compound="center",
        borderwidth=0,relief="flat",highlightthickness=0,
        command=self.log_out_button
        ).place(x=294.5, y=560, width=460, height=70)

    def log_out_button(self):
        user_choice = messagebox.askyesno(
        title="Confirm Logout", message="Are you sure you want to logout?"
        )
        if user_choice:
            self.controller.show_frame(Welcome_Screen)

class LevelSelect(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        tk.Label(self,text="Hello").pack()
        
        # tk.Checkbutton(
        # self, 
        # text="Enable Notifications", 
        # variable=is_checked,
        # command=check_status
        # ).pack()
