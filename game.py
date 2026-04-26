import tkinter as tk
import random

BG_COLOR = "#121212"
TILE_COLOR = "#1E1E1E"
HIGHLIGHT_COLOR = "#FFD54F"
TEXT_COLOR = "#E0E0E0"
ACCENT = "#00C853"
WRONG_COLOR = "#D32F2F"

class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Puzzle Game")
        self.root.geometry("420x500")
        self.root.configure(bg=BG_COLOR)

        self.grid_size = 3
        self.buttons = []
        self.sequence = []
        self.user_input = []
        self.level = 1
        self.is_playing = False
        self.current_step = 0
        self.game_active = False

        self.create_start_screen()

    def create_start_screen(self):
        self.clear_screen()

        frame = tk.Frame(self.root, bg=BG_COLOR)
        frame.pack(expand=True)

        tk.Label(frame, text="Memory Game",
                 font=("Arial", 22, "bold"),
                 fg=ACCENT, bg=BG_COLOR).pack(pady=20)

        tk.Label(frame, text="Select Grid Size",
                 font=("Arial", 14),
                 fg=TEXT_COLOR, bg=BG_COLOR).pack(pady=10)

        for size in [3, 4, 5]:
            btn = tk.Button(
                frame,
                text=f"{size} × {size}",
                font=("Arial", 12, "bold"),
                bg=TILE_COLOR,
                fg=TEXT_COLOR,
                activebackground=ACCENT,
                highlightbackground=TILE_COLOR,  # ✅ Mac fix
                bd=0,
                width=10,
                height=2,
                command=lambda s=size: self.start_game(s)
            )
            btn.pack(pady=8)

    def start_game(self, size):
        self.grid_size = size
        self.sequence = []
        self.user_input = []
        self.level = 1
        self.game_active = True

        self.create_grid()
        self.next_level()

    def create_grid(self):
        self.clear_screen()
        self.buttons = []

        self.info_label = tk.Label(
            self.root,
            text="Level 1",
            font=("Arial", 14, "bold"),
            fg=TEXT_COLOR,
            bg=BG_COLOR
        )
        self.info_label.pack(pady=10)

        grid_frame = tk.Frame(self.root, bg=BG_COLOR)
        grid_frame.pack(expand=True)

        for r in range(self.grid_size):
            row = []
            for c in range(self.grid_size):
                btn = tk.Button(
                    grid_frame,
                    width=6,
                    height=3,
                    bg=TILE_COLOR,
                    fg=TEXT_COLOR,
                    activebackground=ACCENT,
                    highlightbackground=TILE_COLOR,  # ✅ Mac fix
                    bd=0,
                    relief="flat",
                    command=lambda r=r, c=c: self.on_click(r, c)
                )
                btn.grid(row=r, column=c, padx=8, pady=8)
                row.append(btn)
            self.buttons.append(row)

    def disable_buttons(self):
        for row in self.buttons:
            for btn in row:
                btn.config(state="disabled")

    def enable_buttons(self):
        for row in self.buttons:
            for btn in row:
                btn.config(state="normal")

    def next_level(self):
        if not self.game_active:
            return

        self.user_input = []
        self.info_label.config(text=f"Level {self.level} - Watch")

        self.sequence.append((
            random.randint(0, self.grid_size - 1),
            random.randint(0, self.grid_size - 1)
        ))

        self.play_sequence()

    def play_sequence(self):
        self.is_playing = True
        self.disable_buttons()
        self.current_step = 0
        self.show_next_step()

    def show_next_step(self):
        if not self.game_active:
            return

        if self.current_step >= len(self.sequence):
            self.is_playing = False
            self.enable_buttons()
            self.info_label.config(text=f"Level {self.level} - Your Turn")
            return

        r, c = self.sequence[self.current_step]
        self.highlight(r, c)

        self.root.after(800, lambda: self.finish_step(r, c))

    def finish_step(self, r, c):
        if not self.game_active:
            return

        self.unhighlight(r, c)
        self.current_step += 1
        self.root.after(150, self.show_next_step)

    def highlight(self, r, c):
        self.buttons[r][c].config(bg=HIGHLIGHT_COLOR,
                                 highlightbackground=HIGHLIGHT_COLOR)

    def unhighlight(self, r, c):
        self.buttons[r][c].config(bg=TILE_COLOR,
                                 highlightbackground=TILE_COLOR)

    def on_click(self, r, c):
        if self.is_playing or not self.game_active:
            return

        self.highlight(r, c)
        self.root.after(150, lambda: self.unhighlight(r, c))

        self.user_input.append((r, c))
        index = len(self.user_input) - 1

        if self.user_input[index] != self.sequence[index]:
            self.flash_wrong(r, c)
            self.root.after(300, self.game_over)
            return

        if len(self.user_input) == len(self.sequence):
            self.level += 1
            self.root.after(300, self.next_level)

    def flash_wrong(self, r, c):
        self.buttons[r][c].config(bg=WRONG_COLOR,
                                 highlightbackground=WRONG_COLOR)

    def game_over(self):
        self.game_active = False
        self.clear_screen()

        frame = tk.Frame(self.root, bg=BG_COLOR)
        frame.pack(expand=True)

        tk.Label(frame, text="Game Over",
                 font=("Arial", 20, "bold"),
                 fg=WRONG_COLOR, bg=BG_COLOR).pack(pady=10)

        tk.Label(frame, text=f"Score: {self.level - 1}",
                 font=("Arial", 14),
                 fg=TEXT_COLOR, bg=BG_COLOR).pack(pady=10)

        tk.Button(frame, text="Play Again",
                  font=("Arial", 12, "bold"),
                  bg=ACCENT, fg="black",
                  activebackground=ACCENT,
                  highlightbackground=ACCENT,  # ✅ Mac fix
                  bd=0,
                  width=12, height=2,
                  command=self.create_start_screen).pack(pady=15)

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()


root = tk.Tk()
game = MemoryGame(root)
root.mainloop()