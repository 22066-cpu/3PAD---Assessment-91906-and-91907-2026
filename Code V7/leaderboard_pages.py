# leaderboard_pages.py
# The World Leaderboard and Personal Leaderboard pages. Both share almost
# all of their layout and behaviour, so LeaderboardBase does the actual
# work and the two page classes just set a couple of class attributes to
# tell it apart (see the bottom of this file).

import tkinter as tk
from pathlib import Path
from PIL import Image, ImageTk

from pages import Page

RESULTS_LOG_FILE = Path(__file__).parent / "results_log.txt"

# Maps the level numbers used elsewhere in the app (controller.level_selected,
# LevelSelect's buttons) to the level name text that's written into
# results_log.txt, so results can be filtered by level.
LEVEL_NAMES = {
    1: "Multiplication",
    2: "Algebra",
    3: "Order of Op",
}


def load_results():
    """Read results_log.txt and return a list of result dicts.
    Any malformed or legacy lines are skipped rather than raising."""
    results = []

    if not RESULTS_LOG_FILE.exists():
        return results

    with open(RESULTS_LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # Each line looks like:
            # 2026-08-06 09:00:00 | User: Ashton | Level: Multiplication | Time: 45s | Errors: 2
            # Split on "|" and pull out whichever fields are present.
            entry = {}
            for part in line.split("|"):
                part = part.strip()
                if part.startswith("User:"):
                    entry["username"] = part.replace("User:", "").strip()
                elif part.startswith("Level:"):
                    entry["level"] = part.replace("Level:", "").strip()
                elif part.startswith("Time:"):
                    time_str = part.replace("Time:", "").strip().rstrip("s")
                    try:
                        entry["time"] = int(time_str)
                    except ValueError:
                        entry["time"] = None
                elif part.startswith("Errors:"):
                    errors_str = part.replace("Errors:", "").strip()
                    try:
                        entry["errors"] = int(errors_str)
                    except ValueError:
                        entry["errors"] = None

            # Only keep fully-formed, parseable entries. Older log lines
            # saved before usernames were tracked will be skipped here.
            if all(k in entry for k in ("username", "level", "time", "errors")) and entry["time"] is not None:
                results.append(entry)

    return results


class LeaderboardBase(Page):
    """Shared layout and behaviour for the World and Personal leaderboards.
    Subclasses set title_text and personal_only."""

    title_text = "Leaderboard"
    personal_only = False
    max_results = 10

    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        img_title = Image.open(Path(__file__).parent / "background.jpg").resize((790, 100))
        self.bg_title = ImageTk.PhotoImage(img_title)

        img_back_btn = Image.open(Path(__file__).parent / "back_button1.png").resize((80, 60))
        self.back_btn = ImageTk.PhotoImage(img_back_btn)

        img_rd_unselected = Image.open(Path(__file__).parent / "radio_button_unselected.png").resize((235, 63))
        self.rd_unselected = ImageTk.PhotoImage(img_rd_unselected)

        img_rd_selected = Image.open(Path(__file__).parent / "radio_button_selected.png").resize((235, 63))
        self.rd_selected = ImageTk.PhotoImage(img_rd_selected)

        tk.Label(self, text="Flow ", font=("Orbitron", 55, "bold"), fg="#db4a2b",
                 image=self.bg_title, compound="center").place(x=129.5, y=19.6, width=300, height=100)
        tk.Label(self, text="Computing", font=("Orbitron", 55, "bold"), fg="white",
                 image=self.bg_title, compound="center").place(x=370, y=19.6, width=500, height=100)

        tk.Label(self, text=self.title_text, font=("Orbitron", 25, "bold"), fg="#dfe3e8",
                 image=self.bg_title, compound="center").place(x=274.5, y=130, width=500, height=53.1)

        # Level filter tabs
        # Three buttons that switch which level's results are shown.
        # Level 1 (Multiplication) is selected by default, matching self.level below.
        self.level = 1
        self.level_buttons = {}

        self.level1_btn = tk.Button(
            self, text="Multiplication", image=self.rd_selected, compound="center",
            fg="#dfe3e8", font=("Orbitron", 14), borderwidth=0, highlightthickness=0,
            command=lambda: self.select_level(1))
        self.level1_btn.place(x=59, y=200, width=235, height=63)
        self.level_buttons[1] = self.level1_btn

        self.level2_btn = tk.Button(
            self, text="Algebra", image=self.rd_unselected, compound="center",
            fg="#dfe3e8", font=("Orbitron", 14), borderwidth=0, highlightthickness=0,
            command=lambda: self.select_level(2))
        self.level2_btn.place(x=407, y=200, width=235, height=63)
        self.level_buttons[2] = self.level2_btn

        self.level3_btn = tk.Button(
            self, text="Order of Ops", image=self.rd_unselected, compound="center",
            fg="#dfe3e8", font=("Orbitron", 14), borderwidth=0, highlightthickness=0,
            command=lambda: self.select_level(3))
        self.level3_btn.place(x=755, y=200, width=235, height=63)
        self.level_buttons[3] = self.level3_btn

        # Column headers
        # Positioned with the same x-offsets/widths used for each row in
        # refresh() below, so headers line up with data.
        header_frame = tk.Frame(self, bg="#242629")
        header_frame.place(x=59, y=285, width=931, height=40)
        tk.Label(header_frame, text="Rank", font=("Orbitron", 14, "bold"), fg="#db4a2b", bg="#242629").place(x=10, y=8, width=70, height=24)
        tk.Label(header_frame, text="Player", font=("Orbitron", 14, "bold"), fg="#db4a2b", bg="#242629").place(x=100, y=8, width=420, height=24)
        tk.Label(header_frame, text="Time", font=("Orbitron", 14, "bold"), fg="#db4a2b", bg="#242629").place(x=560, y=8, width=180, height=24)
        tk.Label(header_frame, text="Errors", font=("Orbitron", 14, "bold"), fg="#db4a2b", bg="#242629").place(x=760, y=8, width=160, height=24)

        # Results list - just the top results, placed directly in a
        # plain frame. No scrolling needed since the list is capped.
        self.list_frame = tk.Frame(self, bg="#242629")
        self.list_frame.place(x=59, y=330, width=931, height=290)

        tk.Button(
            self, image=self.back_btn, compound="center", borderwidth=0, relief="flat",
            highlightthickness=0, command=self.back
        ).place(x=30, y=35, width=80, height=60)

        # Populate the list immediately with whatever's currently in
        # results_log.txt for level 1.
        self.refresh()

    # Called when a level tab is clicked. Updates which tab looks
    # "selected" (swaps its icon) and reloads the list for that level.
    def select_level(self, level):
        self.level = level
        for lvl, btn in self.level_buttons.items():
            btn.config(image=self.rd_selected if lvl == level else self.rd_unselected)
        self.refresh()

    # Builds the filtered, sorted list of results to display: all results
    # for the currently selected level, further filtered down to just the
    # logged-in user if this is a Personal Leaderboard.
    def get_results(self):
        results = load_results()
        level_name = LEVEL_NAMES.get(self.level)
        results = [r for r in results if r["level"] == level_name]

        if self.personal_only:
            current_user = self.controller.current_user
            results = [r for r in results if r["username"] == current_user]

        # Lower time is better - error penalties are already baked into
        # game_time (each mistake adds 3s), so time alone is a fair rank.
        results.sort(key=lambda r: r["time"])
        return results

    # Clears out whatever rows are currently shown and rebuilds the list
    # from scratch based on get_results(). Called on level changes and
    # whenever MainMenu opens this page, so it's always showing current data.
    def refresh(self):
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        if self.personal_only and not self.controller.current_user:
            tk.Label(
                self.list_frame, text="Log in to see your personal results.",
                font=("Orbitron", 14), fg="#979ea8", bg="#242629"
            ).place(x=10, y=10)
            return

        results = self.get_results()[:self.max_results]

        if not results:
            tk.Label(
                self.list_frame, text="No results yet - go play a round!",
                font=("Orbitron", 14), fg="#979ea8", bg="#242629"
            ).place(x=10, y=10)
            return

        # Build one row per result: a coloured strip (alternating shade
        # for readability) with four labels placed at the same x-offsets
        # as the column headers above, so everything lines up.
        row_height = 28
        for i, result in enumerate(results, start=1):
            row_bg = "#2f3237" if i % 2 == 0 else "#242629"
            row = tk.Frame(self.list_frame, bg=row_bg, width=931, height=row_height)
            row.place(x=0, y=(i - 1) * row_height)

            tk.Label(row, text=str(i), font=("Orbitron", 13), fg="white", bg=row_bg, anchor="w").place(x=10, y=2, width=70, height=24)
            tk.Label(row, text=result["username"], font=("Orbitron", 13), fg="white", bg=row_bg, anchor="w").place(x=100, y=2, width=420, height=24)
            tk.Label(row, text=f"{result['time']}s", font=("Orbitron", 13), fg="white", bg=row_bg, anchor="w").place(x=560, y=2, width=180, height=24)
            tk.Label(row, text=str(result["errors"]), font=("Orbitron", 13), fg="white", bg=row_bg, anchor="w").place(x=760, y=2, width=160, height=24)

    # Goes back to the main menu.
    def back(self):
        from menu_pages import MainMenu
        self.controller.show_frame(MainMenu)


# Shows every player's results for the selected level.
class WorldLeaderboard(LeaderboardBase):
    title_text = "World Leaderboard"
    personal_only = False


# Shows only the logged-in player's own results for the selected level.
class PersonalLeaderboard(LeaderboardBase):
    title_text = "Personal Leaderboard"
    personal_only = True