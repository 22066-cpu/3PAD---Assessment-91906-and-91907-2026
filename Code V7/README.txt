FLOW COMPUTING - MATHS QUIZ GAME
=================================

A Tkinter-based maths quiz game with login/signup, three difficulty
levels, a scratchpad for working out answers, and world/personal
leaderboards.


WHAT YOU NEED TO DOWNLOAD/INSTALL
----------------------------------

1. Python
   Python 3.9+ is recommended.

2. Python packages
   The game uses tkinter (usually bundled with Python) and Pillow for
   image handling.

       pip install Pillow

   Note: On some Linux distros tkinter isn't bundled with Python and
   needs to be installed separately, e.g. sudo apt install python3-tk

3. The Orbitron font
   Almost all the text in the game (titles, buttons, labels) uses the
   Orbitron font. If it isn't installed on your system, Tkinter will
   silently fall back to a default font, so things will still work -
   but it won't look right.

   - Download it for free from Google Fonts:
     https://fonts.google.com/specimen/Orbitron
   - Install it like any other font:
       Windows: unzip, right-click the .ttf files -> "Install"
       macOS:   unzip, double-click the .ttf files -> "Install Font"
       Linux:   copy the .ttf files to ~/.local/share/fonts (or
                /usr/share/fonts) and run: fc-cache -f -v

4. Image assets
   All the .py files expect a set of image files to live in the same
   folder as the scripts. Make sure these are present:

       background.jpg
       button_background.png
       back_button1.png
       radio_button_selected.png
       radio_button_unselected.png
       multiplication.JPG
       algebra.png
       order_of_opps.png
       game_question_frame_photo.png
       time_frame_image.png
       num_button_background.png
       rocketship.png
       rubbish_bin_icon.png
       working_pad_background.png (optional - the scratchpad falls
           back to a plain background if this is missing)

   Two more files are created automatically the first time you use the
   app, so you don't need to add them yourself:
       user_info.txt   - stores accounts as "username,password" lines
       results_log.txt - stores every completed round's results


HOW TO RUN IT
-------------

From the project folder:

    python Main.py

This opens a fixed-size window (1049x687) starting on the Welcome
screen.


HOW TO PLAY
-----------

1. Welcome screen
   Choose Login (if you already have an account), Signup (to create
   one), or Exit to quit.
   You don't strictly need an account to play - results are still
   saved under the name "Guest" if you're not logged in - but you'll
   need to be logged in to see your results on the Personal
   Leaderboard.

2. Signup
   Pick a username (3-20 characters) and password (6-20 characters).
   This just creates the account; you're sent back to the Welcome
   screen to log in with it afterwards.

3. Main Menu
   Once logged in (or from the welcome flow), you can:
       Let's Play!          - start a round
       World Leaderboard     - see the fastest times from everyone
       Personal Leaderboard  - see just your own times
       Logout

4. Select a Level
   Choose a topic before you start:
       Multiplication        - simple multiplication questions
       Algebra                - solve for x in a one-step equation
       Order of Operations   - evaluate an expression using correct
                                 precedence (multiplication before
                                 addition/subtraction, unless brackets
                                 say otherwise)
   Click a level to preview it, then hit Start!

5. Playing a round
   - Each round is 20 questions.
   - Type your answer using the on-screen number pad (or your
     keyboard), then press Ent or Enter to submit.
   - Use the scratchpad on the left to work things out by hand with
     your mouse - it's just for you, nothing on it is checked. The bin
     icon clears it.
   - A timer counts up the whole round. Every wrong answer adds a
     3-second penalty and lets you try again - so both speed and
     accuracy affect your final time.
   - You can hit the back button at any time to end the run early
     (you'll be asked to confirm).

6. Results screen
   After your 20th question, you'll see your total time and error
   count. Your result is automatically saved to the leaderboard. From
   here you can Try Again (pick a new level) or Return to Menu.

7. Leaderboards
   Switch between Multiplication / Algebra / Order of Ops tabs to see
   the top 10 fastest times for that level, ranked by time (lower is
   better, since error penalties are already baked in).


PROJECT FILES
-------------

    Main.py                - App entry point - creates the window and
                              all pages
    pages.py                - Base Page class shared by every screen
                              (background image)
    menu_pages.py            - Welcome, Login, Signup, and Main Menu
                              screens
    game_pages.py            - Level Select, the gameplay screen, and
                              Results screen
    question_generator.py    - Generates random questions for each
                              level
    leaderboard_pages.py      - World and Personal leaderboard screens
    user_info.txt             - Auto-created - stores accounts
    results_log.txt           - Auto-created - stores every round's
                              results