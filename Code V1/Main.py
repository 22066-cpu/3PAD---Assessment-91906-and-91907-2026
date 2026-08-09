import tkinter as tk
from tkinter import messagebox

class Page(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller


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

        for F in (Welcome_Screen,LoginPage, SignupPage, MainMenu):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(Welcome_Screen)

    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()


class Welcome_Screen(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        

        tk.Label(self, text="Welcome to", font=("Arial", 12)).pack(pady=5)
        tk.Label(self, text="Flow Computing", font=("Arial", 25)).pack(pady=5)

        tk.Button(
            self,
            text="Login",
            command=lambda: controller.show_frame(LoginPage)
        ).pack(pady=8)

        tk.Button(
            self,
            text="Signup",
            command=lambda: controller.show_frame(SignupPage)
        ).pack(pady=8)

        tk.Button(self,text="Exit",command=self.exit_button).pack(pady=8)

    def exit_button(self):
        user_choice = messagebox.askyesno(
        title="Confirm Exit", message="Are you sure you want to exit the application?"
        )
        if user_choice:
            self.controller.destroy()





class LoginPage(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        tk.Label(self, text="Flow Computing", font=("Arial", 25)).pack(pady=5)
        tk.Label(self, text="Login Page", font=("Arial", 12)).pack(pady=5)

        tk.Label(self, text="Username", font=("Arial", 12)).pack(pady=5)
        self.username = tk.Entry(self)
        self.username.pack()

        tk.Label(self, text="Password", font=("Arial", 12)).pack(pady=5)
        self.user_pass = tk.Entry(self)
        self.user_pass.pack()
        
        tk.Button(self,text="Login!",command=self.login).pack()
        tk.Button(
            self,
            text="Back",
            command=lambda: controller.show_frame(Welcome_Screen)
        ).pack()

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

        tk.Label(self, text="Flow Computing", font=("Arial", 25)).pack(pady=5)
        tk.Label(self, text="Sign Up", font=("Arial", 12)).pack(pady=5)

        tk.Label(self, text="New Username", font=("Arial", 10)).pack(pady=5)
        self.new_user = tk.Entry(self,)
        self.new_user.pack()    

        tk.Label(self, text="New Password", font=("Arial", 10)).pack(pady=5)
        self.new_pass = tk.Entry(self,)
        self.new_pass.pack()

        tk.Button(self,text="Signup",command=self.signup).pack()
        tk.Button(
            self,
            text="Back",
            command=lambda: controller.show_frame(Welcome_Screen)
        ).pack()

    def signup(self):
        new_username = self.new_user.get()
        new_password = self.new_pass.get()
        # print("Username:", new_username)
        # print("Password:", new_password)
        
        # Add code about limiting the length of the pass and user
        
        from pathlib import Path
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
        tk.Label(self, text="Welcome to", font=("Arial", 12)).pack(pady=5)
        tk.Label(self, text="Flow Computing", font=("Arial", 25)).pack(pady=5)

        tk.Label(self)

        tk.Button(self,text="Lets Play!").pack(pady=8)
        tk.Button(self,text="World Leaderboard").pack(pady=8)
        tk.Button(self,text="Personal Leaderboard").pack(pady=8)

        

        tk.Button(self,text="Log Out",command=self.log_out_button).pack(pady=3)

    def log_out_button(self):
        user_choice = messagebox.askyesno(
        title="Confirm Logout", message="Are you sure you want to logout?"
        )
        if user_choice:
            self.controller.show_frame(Welcome_Screen)




if __name__ == "__main__":
    app = Application()
    app.mainloop()