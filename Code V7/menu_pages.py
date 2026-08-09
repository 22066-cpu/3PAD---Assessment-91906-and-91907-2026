
# menu_pages.py
# All the non-gameplay pages: the welcome screen, login/signup, and the
# main menu (with the logic to open the two leaderboard pages).

import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from PIL import Image, ImageTk

from pages import Page


# The very first screen shown when the app opens. Just three buttons:
# Login, Signup, and Exit.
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


        # Goes to the LoginPage.
        tk.Button(
        self,
        text="Login", 
        font=("Orbitron", 20),
        fg="#dfe3e8",
        image=self.bg_btn,
        compound="center",borderwidth=0, relief="flat", highlightthickness=0,
        command=lambda: controller.show_frame(LoginPage),
        ).place(x=294.5, y=290, width=460, height=70)

        # Goes to the SignupPage.
        tk.Button(
            self,
            text="Signup",font=("Orbitron", 20),fg="#dfe3e8",image=self.bg_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,
            command=lambda: controller.show_frame(SignupPage)
        ).place(x=294.5, y=410, width=460, height=70)

        # Closes the whole app (after a confirmation prompt).
        tk.Button(self,text="Exit",font=("Orbitron", 20,),
            command=self.exit_button,fg="#dfe3e8",image=self.bg_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,
            ).place(x=294.5, y=530, width=460, height=70)
        

    # Confirms with the user before actually closing the app.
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

    # Checks the entered username/password against user_info.txt (one
    # "username,password" pair per line) and logs the player in if they
    # match. On success, remembers who's logged in via
    # controller.current_user so other pages (like the personal
    # leaderboard and results log) know whose account this is.
    def login(self):
        username = self.username.get()
        password = self.user_pass.get()

        from pathlib import Path

        script_dir = Path(__file__).parent
        file_path = script_dir / "user_info.txt"

        # Create the file if this is the very first login attempt and it
        # doesn't exist yet, so the read below doesn't crash.
        try:
            with open(file_path, "x") as file:
                pass
        except FileExistsError:
            pass
        
        with open(file_path, "r", encoding="utf-8") as file:
            users = file.readlines()

        for user in users:
            saved_username, saved_password = user.strip().split(",")

            if username == saved_username and password == saved_password:
                messagebox.showinfo("Success", "Logged in")
                
                self.controller.current_user = username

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
    
        tk.Label(self, text="Signup Page",font=("Orbitron", 25,"bold"),fg="#dfe3e8",image=self.bg_title,compound="center").place(x=399.5, y=113.5, width=300, height=53.1)
        
        tk.Label(self, text="New Username:", font=("Orbitron", 30),fg="white",image=self.bg_title,compound="center").place(x=150, y=300, width=350, height=70)
        self.new_user = tk.Entry(self,font=("Orbitron", 30),fg="#3d3d3d")
        self.new_user.place(x=524.5, y=300, width=360.8, height=70)

        tk.Label(self, text="New Password:",font=("Orbitron", 30),fg="#dfe3e8",image=self.bg_title,compound="center").place(x=150, y=400, width=350, height=70)
        self.new_pass = tk.Entry(self,font=("Orbitron", 30),fg="#3d3d3d")
        self.new_pass.place(x=524.5, y=400, width=360.8, height=70)

        tk.Button(self,text="Start!",font=("Orbitron", 20),fg="#dfe3e8",image=self.bg_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,command=self.signup).place(x=294.5, y=550, width=460, height=70)

        tk.Button(
            self,
            image=self.back_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,
            command=lambda: controller.show_frame(Welcome_Screen)
        ).place(x=30, y=35, width=80, height=60)

    # Validates the new username/password, checks for a duplicate
    # username against user_info.txt, then appends the new account as a
    # "username,password" line. Note: this only creates the account - it
    # does not log the player in, so they're sent back to Welcome_Screen
    # to log in with their new details.
    def signup(self):
        new_username = self.new_user.get()
        new_password = self.new_pass.get()
        # print("Username:", new_username)
        # print("Password:", new_password)
        
        # Add code about  checking if the user already exists in the file and if the user already exists, show a messagebox saying "User already exists" and return from the function.
        if len(new_username) < 3 or len(new_username) > 20:
            messagebox.showerror("Error", "Username must be between 3 and 20 characters long.")
            return

        if len(new_password) < 6 or len(new_password) > 20:
            messagebox.showerror("Error", "Password must be between 6 and 20 characters long.")
            return

        script_dir = Path(__file__).parent
        file_path = script_dir / "user_info.txt"

        # Reject the signup if the username is already taken.
        if file_path.exists():
            with open(file_path, "r", encoding="utf-8") as file:
                for line in file:
                    saved_username, _ = line.strip().split(",")
                    if new_username == saved_username:
                        messagebox.showerror("User already exists", "User already exists")
                        return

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


        tk.Button(self,text="Lets Play!",font=("Orbitron", 20),
        fg="#dfe3e8",image=self.bg_btn,compound="center",borderwidth=0,
        relief="flat", highlightthickness=0,command=self.play).place(x=294.5, y=230, width=460, height=70)
       
        tk.Button(self,text="World Leaderboard",font=("Orbitron", 20,),
            command=self.world_leaderboard,fg="#dfe3e8",image=self.bg_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,).place(x=294.5, y=320, width=460, height=70)
        
        tk.Button(self,text="Personal Leaderboard",font=("Orbitron", 20,),
            command=self.personal_leaderboard,fg="#dfe3e8",image=self.bg_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,).place(x=294.5, y=410, width=460, height=70)

        tk.Button(self,text="Logout",font=("Orbitron", 20,),
            command=self.log_out_button,fg="#db4a2b",image=self.bg_btn,
            compound="center",borderwidth=0, relief="flat", highlightthickness=0,).place(x=294.5, y=560, width=460, height=70)

    # Starts a game by sending the player to pick a level.
    def play(self):
        from game_pages import LevelSelect
        self.controller.show_frame(LevelSelect)

    # Opens the World Leaderboard. refresh() is called first so the list
    # shows the latest results rather than whatever it last displayed.
    def world_leaderboard(self):
        from leaderboard_pages import WorldLeaderboard
        self.controller.frames[WorldLeaderboard].refresh()
        self.controller.show_frame(WorldLeaderboard)

    # Same idea, but for the logged-in player's own results only.
    def personal_leaderboard(self):
        from leaderboard_pages import PersonalLeaderboard
        self.controller.frames[PersonalLeaderboard].refresh()
        self.controller.show_frame(PersonalLeaderboard)

    # Confirms with the user, then clears the logged-in user and returns
    # to the welcome screen.
    def log_out_button(self):
        user_choice = messagebox.askyesno(
        title="Confirm Logout", message="Are you sure you want to logout?"
        )
        if user_choice:
            self.controller.current_user = None
            self.controller.show_frame(Welcome_Screen)


   