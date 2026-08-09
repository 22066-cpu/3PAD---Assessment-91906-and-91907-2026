import tkinter as tk
from pages import Page
from tkinter import messagebox
from pathlib import Path
from PIL import Image, ImageTk
import time

# game_pages.py
# The actual gameplay side of the app: choosing a level (LevelSelect),
# playing a round (GamePage), and viewing the score afterwards (ResultsPage).

# LevelSelect lets the player pick which topic (Multiplication, Algebra, or
# Order of Operations) to play before starting a round on GamePage.
class LevelSelect(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        # Preview images shown next to the level buttons - one per level.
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

        # Radio-button style images for the three level options - selected
        # vs unselected versions, swapped in select_level() below.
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
        # Shows the name of whichever level is currently selected.
        self.level_topic = tk.Label(
            self,
            text="Multiplication",
            font=("Orbitron", 25, "bold"),fg="#db4a2b",image=self.bg_title,compound="center")
        self.level_topic.place(x=524.5, y=187.5, width=400, height=76.6)

        # Preview image for whichever level is currently selected.
        self.level_image = tk.Label(self, image=self.level1_image, borderwidth=0)
        self.level_image.place(x=630, y=284.8)
        
        # Multiplication is selected by default.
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
        
    # Called when a level button is clicked. Updates which button looks
    # selected, and swaps the topic name/preview image to match.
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

        
    # Stores the chosen level on the controller (so GamePage/question_generator
    # know what to ask), resets GamePage's round state back to zero, then
    # starts the timer and the first question.
    def start_game(self):
        selected_level = self.level
        self.controller.level_selected = selected_level
        if self.level == 1:
            self.controller.level_name = "Multiplication"
        elif self.level == 2:
            self.controller.level_name = "Algebra"
        elif self.level == 3:
            self.controller.level_name = "Order of Op"

        self.controller.frames[GamePage].level_info.config(text=f"Topic: {self.controller.level_name}")    

        game_page = self.controller.frames[GamePage]
        game_page.game_time = 0
        game_page.question_number = 0
        game_page.score = 0
        game_page.errors = 0

        game_page.load_question()
        game_page.start_timer()
        self.controller.show_frame(GamePage)

    # Returns to the main menu.
    def back(self):
        from menu_pages import MainMenu
        self.controller.show_frame(MainMenu)


class GamePage(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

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

        # Image for the Clear canvas Button
        img_rubbish = Image.open(Path(__file__).parent / "rubbish_bin_icon.png").resize((24, 27))
        self.rubbish_icon = ImageTk.PhotoImage(img_rubbish)   

        # Image for the game questions background frame
        img_game_background = Image.open(Path(__file__).parent / "game_question_frame_photo.png").resize((751, 240))
        self.game_background = ImageTk.PhotoImage(img_game_background)   

        # Image for the Time background frame
        img_time_background = Image.open(Path(__file__).parent / "time_frame_image.png").resize((247, 188))
        self.time_background = ImageTk.PhotoImage(img_time_background)  

        # Image for the number pad buttons
        img_num_pad_background = Image.open(Path(__file__).parent / "num_button_background.png").resize((75, 67))
        self.num_pad_background = ImageTk.PhotoImage(img_num_pad_background)   

        # Image for the number pad buttons
        img_rocketship = Image.open(Path(__file__).parent / "rocketship.png").resize((163, 227))
        self.rocketship = ImageTk.PhotoImage(img_rocketship) 

        # Question Generating  
        from question_generator import GenerateQuestion
        self.question_generator = GenerateQuestion()
        self.current_question = ""
        self.current_answer = 0
        self.score = 0
        self.question_number = 0
        self.errors = 0
        # Timer variables
        self.game_time = 0
        self.timer_running = False



        tk.Label(self, text="Flow ", font=("Orbitron", 33,"bold"),fg="#db4a2b",image=self.bg_title,compound="center").place(x=311.8, y=22.6, width=155.5, height=71.5)
        tk.Label(self, text="Computing", font=("Orbitron", 33,"bold"),fg="white",image=self.bg_title,compound="center").place(x=467.3, y=22.6, width=269.6, height=71.5)
        tk.Label(self,image=self.rocketship).place(x=829.6,y=125.5,width=163,height=227)
        # Appends the pressed digit onto whatever's already typed in the answer box.
        def press_number(number):
            self.answer_box.insert(tk.END, str(number))

        # Number Pad Buttons
        # A 3x4 grid (1-9, delete, 0, enter) instead of a normal keyboard,
        # since answers only need digits.
        tk.Button(self,text="1",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=lambda: press_number(1)).place(x=505.2,y=380.7,width=75,height=66.8)
        tk.Button(self,text="2",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=lambda: press_number(2)).place(x=585.7,y=380.7,width=75,height=66.8)
        tk.Button(self,text="3",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=lambda: press_number(3)).place(x=665.9,y=380.7,width=75,height=66.8)
        tk.Button(self,text="4",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=lambda: press_number(4)).place(x=505.2,y=452.5,width=75,height=66.8)
        tk.Button(self,text="5",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=lambda: press_number(5)).place(x=585.7,y=452.5,width=75,height=66.8)
        tk.Button(self,text="6",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=lambda: press_number(6)).place(x=665.9,y=452.5,width=75,height=66.8)
        tk.Button(self,text="7",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=lambda: press_number(7)).place(x=505.4,y=524.2,width=75,height=66.8)
        tk.Button(self,text="8",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=lambda: press_number(8)).place(x=585.9,y=524.2,width=75,height=66.8)
        tk.Button(self,text="9",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=lambda: press_number(9)).place(x=666.2,y=524.2,width=75,height=66.8)
        tk.Button(self,text="⌦",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=self.delete_number).place(x=505.2,y=595.8,width=75,height=66.8)
        tk.Button(self,text="0",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=lambda: press_number(0)).place(x=585.7,y=595.8,width=75,height=66.8)
        tk.Button(self,text="Ent",image=self.num_pad_background,compound="center",fg="#000000",font=("Orbitron", 28),borderwidth=0,highlightthickness=0,command=self.check_answer).place(x=665.9,y=595.8,width=75,height=66.8)

        # Time Box with background image.
        time_frame = tk.Frame(self, width=247, height=187.8)
        time_frame.place(x=767.9, y=377.2, width=247, height=187.8)

        time_frame = tk.Canvas(time_frame,width=247,height=187.8,highlightthickness=0)
        time_frame.pack(expand=True)
        time_frame.create_image(0, 0,image=self.time_background,anchor="nw")
        # Shows which topic is currently being played (set from LevelSelect.start_game()).
        self.level_info = tk.Label(self, text=f"Topic: {self.controller.level_name}", font=("Orbitron", 15), fg="#fdfdfd", bg="#242629")
        self.level_info.place(x=811.6, y=635.1, width=210, height=27.8)
        self.timer_label = tk.Label(
            self,text="Time: 0s",font=("Orbitron", 20, "bold"),fg="white",bg="#242629")
        self.timer_label.place(x=825,y=450,width=150,height=40)

        self.question_counter = tk.Label(self,text="Question: 0/20",font=("Orbitron", 15),fg="white",bg="#242629")
        self.question_counter.place(x=811.6, y=605, width=180, height=27.8)
            
        # Question Box with background image.
        game_question_frame = tk.Frame(self, width=200, height=150)
        game_question_frame.place(x=25.4, y=120.6, width=751, height=240)

        game_question_background = tk.Canvas(game_question_frame,width=751,height=240,highlightthickness=0)
        game_question_background.pack(expand=True)

        game_question_background.create_image(0, 0,image=self.game_background,anchor="nw")

        # Where the player types their answer. Pressing Enter submits it,
        # same as clicking the "Ent" number pad button.
        self.answer_box = tk.Entry(game_question_frame,bg="#979ea8",fg="white",font=("Times New Roman", 20))
        game_question_background.create_window(
            650, 120,     # x, y within the question frame
            window=self.answer_box,
            width=108,
            height=52
        )
        # Lets the player press Enter instead of clicking "Ent" to submit.
        self.answer_box.bind("<Return>", lambda event: self.check_answer())

        self.question_label = tk.Label(game_question_frame,text="",font=("Orbitron", 30),bg="#242629",fg="white")
        game_question_background.create_window(260,120,window=self.question_label)

        # Drawing Canvas
        # A scratchpad the player can draw/work out answers on. Purely
        # visual; nothing drawn here is checked.
        self.canvas_width = 442 
        self.canvas_height = 286  
        try:
            img_draw_bg = Image.open(Path(__file__).parent / "working_pad_background.png").resize((self.canvas_width, self.canvas_height))
            self.draw_bg = ImageTk.PhotoImage(img_draw_bg)
        except Exception:
            # Falls back to a plain coloured background if the pad image
            # is missing, instead of crashing the whole page.
            self.draw_bg = None

        self.draw_canvas = tk.Canvas(
            self, 
            width=self.canvas_width, 
            height=self.canvas_height, 
            highlightthickness=0, 
        )

        self.draw_canvas.place(x=25.4,y=383.2)

        if self.draw_bg:
            self.draw_canvas.create_image(0, 0, image=self.draw_bg, anchor="nw")
        else:
            self.draw_canvas.config(bg="#242629")

        # Clearing Canvas Button
        self.clear_btn = tk.Button(self.draw_canvas,image=self.rubbish_icon,command=self.clear_canvas,borderwidth=0,relief="flat",highlightthickness=0)
        self.draw_canvas.create_window(
            410, 255,
            window=self.clear_btn)

        self.last_x, self.last_y = None, None

        # Draw a line following the mouse while the left button is held
        # down, and reset the "last position" once it's released so the
        # next stroke starts fresh instead of connecting to the old one.
        self.draw_canvas.bind("<B1-Motion>", self.paint)
        self.draw_canvas.bind("<ButtonRelease-1>", self.reset_paint)


    
    # Removes the last typed character from the answer box (the "⌦" key).
    def delete_number(self):
        self.answer_box.delete(len(self.answer_box.get()) - 1, tk.END)

    # Draws a line segment from the last recorded mouse position to the
    # current one, so a continuous stroke appears as the mouse moves.
    def paint(self, event):
        if self.last_x is not None and self.last_y is not None:
            self.draw_canvas.create_line(
                self.last_x, self.last_y, event.x, event.y,
                fill="#db4a2b", width=4, capstyle=tk.ROUND, smooth=True, tags="ink"
            )
        self.last_x, self.last_y = event.x, event.y

    # Called when the mouse button is released, so the next stroke starts
    # a new line instead of connecting back to wherever drawing last stopped.
    def reset_paint(self, event):
            self.last_x = None
            self.last_y = None

    # Wipes only the drawn ink (tagged "ink") off the canvas, leaving the
    # background image in place.
    def clear_canvas(self):
        self.draw_canvas.delete("ink")
        self.last_x = None
        self.last_y = None

    
    # Confirms with the player, then sends them back to the main menu.
    def back(self):
        user_choice = messagebox.askyesno(
                title="End Run?", message="Are you sure you want to End Run?"
                )
        if user_choice:
            from menu_pages import MainMenu
            self.controller.show_frame(MainMenu)

    # Generates and displays the next question, or ends the round once 20
    # questions have been answered.
    def load_question(self):

        if self.question_number >= 20:
            self.end_game()
            return

        self.question_number += 1
        
        self.question_counter.config(text=f"Question: {self.question_number}/20")

        question, answer = self.question_generator.generate_question(self.controller.level_selected)

        self.current_question = question
        self.current_answer = answer

        self.question_label.config(text=question)

        self.answer_box.delete(0, tk.END)

        self.clear_canvas()

    # Reads whatever's in the answer box, checks it against the current
    # question's answer, and either advances to the next question or adds
    # a time penalty and lets the player try again.
    def check_answer(self):

        user_answer = self.answer_box.get()

        if user_answer == "":
            return
        try:
            user_answer = int(user_answer)
        except ValueError:
            messagebox.showerror("Error", "Please enter a number.")
            return
        if user_answer == self.current_answer:
            self.score += 1
            messagebox.showinfo("Correct!", "Nice!")
            self.load_question()
        else:
            self.errors += 1
            self.add_time_penalty()
            messagebox.showerror( "Incorrect", "Try again." )
            self.answer_box.delete(0, tk.END)

    # Starts the once-per-second timer loop, but only if it isn't already
    # running (so calling this twice doesn't create two overlapping loops).
    def start_timer(self):
        if not self.timer_running:
            self.timer_running = True
            self.update_timer()


    # Ticks the timer forward by one second and reschedules itself, as
    # long as timer_running is still True. Uses Tkinter's after() rather
    # than a real thread/sleep loop, which is the standard way to do
    # repeating timers in Tkinter without freezing the GUI.
    def update_timer(self):
        if self.timer_running:
            self.game_time += 1
            self.timer_label.config(text=f"Time: {self.game_time}s")

            self.after(1000, self.update_timer)


    # Adds a 3-second penalty to the timer for each wrong answer, so the
    # final time reflects both speed and accuracy - which is also why the
    # leaderboard can just sort by time alone (see leaderboard_pages.py).
    def add_time_penalty(self):
        self.game_time += 3
        self.timer_label.config(text=f"Time: {self.game_time}s")

    # Stops the timer, saves the result to file, and shows the ResultsPage.
    def end_game(self):
        self.timer_running = False

        self.save_results_to_file(self.game_time, self.errors)

        results_page = self.controller.frames[ResultsPage]
        results_page.display_results(self.game_time, self.errors)
        self.controller.show_frame(ResultsPage)


    # Appends this round's result as one line in results_log.txt, tagged
    # with the logged-in username (or "Guest" if nobody's logged in) so
    # the leaderboard pages can read it back later.
    def save_results_to_file(self, game_time, errors):
        username = self.controller.current_user or "Guest"
        with open(RESULTS_LOG_FILE, "a", encoding="utf-8") as f:
            f.write(
                f"{time.strftime('%Y-%m-%d %H:%M:%S')} | "
                f"User: {username} | "
                f"Level: {self.controller.level_name} | "
                f"Time: {game_time}s | "
                f"Errors: {errors}\n"
            )


RESULTS_LOG_FILE = Path(__file__).parent / "results_log.txt"

# Shown after a round ends. Displays the final time/errors and lets the
# player either play again or return to the main menu.
class ResultsPage(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        img_btn = Image.open(Path(__file__).parent / "button_background.png").resize((460, 70))
        self.bg_btn = ImageTk.PhotoImage(img_btn)

        img_title = Image.open(Path(__file__).parent / "background.jpg").resize((790, 100))
        self.bg_title = ImageTk.PhotoImage(img_title)

        tk.Label(self, text="Results", font=("Orbitron", 40, "bold"),
                 fg="#db4a2b", image=self.bg_title, compound="center"
                 ).place(x=294.5, y=60, width=380, height=90)

        self.time_label = tk.Label(self, text="", font=("Orbitron", 26, "bold"),
                                    fg="white", bg="#242629")
        self.time_label.place(x=294.5, y=230, width=460, height=45)

        self.errors_label = tk.Label(self, text="", font=("Orbitron", 26, "bold"),
                                      fg="#db4a2b", bg="#242629")
        self.errors_label.place(x=294.5, y=290, width=460, height=45)

        tk.Button(self, text="Try Again", font=("Orbitron", 20), fg="#db4a2b",
                  image=self.bg_btn, compound="center", borderwidth=0,
                  relief="flat", highlightthickness=0,
                  command=self.try_again).place(x=294.5, y=420, width=460, height=70)

        tk.Button(self, text="Return to Menu", font=("Orbitron", 20), fg="#db4a2b",
                  image=self.bg_btn, compound="center", borderwidth=0,
                  relief="flat", highlightthickness=0,
                  command=self.return_to_menu).place(x=294.5, y=500, width=460, height=70)

    # Fills in the final time/errors text. Called from GamePage.end_game().
    def display_results(self, game_time, errors):
        self.time_label.config(text=f"Time: {game_time}s")
        self.errors_label.config(text=f"Errors: {errors}")

    # Goes back to LevelSelect to start another round.
    def try_again(self):
        self.controller.show_frame(LevelSelect)

    # Returns to the main menu.
    def return_to_menu(self):
        from menu_pages import MainMenu
        self.controller.show_frame(MainMenu)