import tkinter as tk
from tkinter import font as tkfont
import random

# Sleek modern themes inspired by Catppuccin
THEMES = {
    "dark": {
        "bg": "#1E1E2E",          # Deep slate background
        "card_bg": "#181825",     # Darker card container background
        "grid_lines": "#45475A",  # Charcoal line divider
        "cell_bg": "#11111B",     # Deep black cell background
        "cell_hover": "#313244",  # Lighter grey highlight on hover
        "text": "#CDD6F4",        # Soft white text
        "text_muted": "#89DCEB",  # Modern cyan subtext
        "color_x": "#F38BA8",     # Coral Red for X
        "color_o": "#89B4FA",     # Sky Blue for O
        "color_win": "#A6E3A1",   # Pastel Green for victory
        "btn_bg": "#313244",      # Flat button background
        "btn_fg": "#CDD6F4",      # Flat button text
        "btn_hover": "#45475A"    # Flat button hover background
    },
    "light": {
        "bg": "#EFF1F5",          # Clean off-white background
        "card_bg": "#E6E9EF",     # Soft light grey card container
        "grid_lines": "#CCD0DA",  # Light outline divider
        "cell_bg": "#FFFFFF",     # Crisp white cell background
        "cell_hover": "#DCE0E8",  # Light grey highlight on hover
        "text": "#4C4F69",        # Charcoal text
        "text_muted": "#179299",  # Modern teal subtext
        "color_x": "#D20F39",     # Rich Red for X
        "color_o": "#1E66F5",     # Rich Blue for O
        "color_win": "#40A02B",   # Vibrant Green for victory
        "btn_bg": "#DCE0E8",      # Flat button background
        "btn_fg": "#4C4F69",      # Flat button text
        "btn_hover": "#CCD0DA"    # Flat button hover background
    }
}

def bind_hover(widget, hover_bg, normal_bg):
    """Binds mouse enter and leave events to a widget to change its background color."""
    widget.bind("<Enter>", lambda e: widget.config(bg=hover_bg))
    widget.bind("<Leave>", lambda e: widget.config(bg=normal_bg))

class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe Royale")
        self.root.resizable(False, False)
        
        # Core game state
        self.board = [None] * 9
        self.game_mode = "PvAI"      # Modes: "PvP" (local two player) or "PvAI" (vs computer)
        self.difficulty = "Medium"  # Difficulty levels: "Easy", "Medium", "Expert"
        self.scores = {"X": 0, "O": 0, "Draw": 0}
        self.starting_player = "X"
        self.current_player = "X"
        self.game_over = False
        self.winning_combo = None
        
        # UI & Animation state
        self.is_animating = False
        self.hovered_idx = None
        self.current_theme = "dark"
        
        # Build interface
        self.create_widgets()
        
        # Center the window and set default height based on PvAI mode
        self.center_window(420, 690)
        
        # Apply the default theme values
        self.apply_theme()
        
    def center_window(self, width, height):
        """Centers the tkinter window on the screen."""
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        
    def create_widgets(self):
        """Constructs the UI component structure."""
        # Main layout frame
        self.root_frame = tk.Frame(self.root)
        self.root_frame.pack(fill="both", expand=True, padx=20, pady=15)
        
        # HEADER LAYER (Title & Theme Switcher)
        self.header_frame = tk.Frame(self.root_frame)
        self.header_frame.pack(fill="x", pady=(0, 10))
        
        self.title_label = tk.Label(
            self.header_frame, text="Tic-Tac-Toe",
            font=("Segoe UI", 20, "bold")
        )
        self.title_label.pack(side="left")
        
        self.theme_btn = tk.Button(
            self.header_frame, text="🌙 Dark",
            font=("Segoe UI", 9, "bold"), bd=0, relief="flat", highlightthickness=0,
            padx=12, pady=4, cursor="hand2", command=self.toggle_theme
        )
        self.theme_btn.pack(side="right")
        
        # SETTINGS PANEL (Game Mode and Difficulty Level Selectors)
        self.settings_frame = tk.Frame(self.root_frame)
        self.settings_frame.pack(fill="x", pady=(0, 10))
        
        # Mode Selection Control
        self.mode_frame = tk.Frame(self.settings_frame)
        self.mode_frame.pack(fill="x", pady=(0, 8))
        
        self.btn_pvp = tk.Button(
            self.mode_frame, text="Local 2 Player",
            font=("Segoe UI", 9, "bold"), bd=0, relief="flat", highlightthickness=0,
            height=1, cursor="hand2", command=lambda: self.change_mode("PvP")
        )
        self.btn_pvp.pack(side="left", fill="x", expand=True, padx=(0, 4))
        
        self.btn_pvai = tk.Button(
            self.mode_frame, text="VS Computer",
            font=("Segoe UI", 9, "bold"), bd=0, relief="flat", highlightthickness=0,
            height=1, cursor="hand2", command=lambda: self.change_mode("PvAI")
        )
        self.btn_pvai.pack(side="right", fill="x", expand=True, padx=(4, 0))
        
        # Difficulty Selection Control (Only packed/shown during PvAI mode)
        self.diff_frame = tk.Frame(self.settings_frame)
        self.diff_frame.pack(fill="x", pady=(0, 8))
        
        self.btn_easy = tk.Button(
            self.diff_frame, text="Easy",
            font=("Segoe UI", 9, "bold"), bd=0, relief="flat", highlightthickness=0,
            cursor="hand2", command=lambda: self.change_difficulty("Easy")
        )
        self.btn_easy.pack(side="left", fill="x", expand=True, padx=(0, 2))
        
        self.btn_med = tk.Button(
            self.diff_frame, text="Medium",
            font=("Segoe UI", 9, "bold"), bd=0, relief="flat", highlightthickness=0,
            cursor="hand2", command=lambda: self.change_difficulty("Medium")
        )
        self.btn_med.pack(side="left", fill="x", expand=True, padx=(2, 2))
        
        self.btn_exp = tk.Button(
            self.diff_frame, text="Expert",
            font=("Segoe UI", 9, "bold"), bd=0, relief="flat", highlightthickness=0,
            cursor="hand2", command=lambda: self.change_difficulty("Expert")
        )
        self.btn_exp.pack(side="right", fill="x", expand=True, padx=(2, 0))
        
        # SCOREBOARD PANEL
        self.scoreboard_frame = tk.Frame(self.root_frame)
        self.scoreboard_frame.pack(fill="x", pady=(0, 15))
        
        # Player 1 (X) Scoreboard Card
        self.p1_card = tk.Frame(self.scoreboard_frame)
        self.p1_card.pack(side="left", fill="both", expand=True, padx=(0, 5))
        
        self.p1_strip = tk.Frame(self.p1_card, height=4)
        self.p1_strip.pack(side="top", fill="x")
        
        self.p1_container = tk.Frame(self.p1_card)
        self.p1_container.pack(fill="both", expand=True, padx=10, pady=8)
        
        self.p1_name = tk.Label(
            self.p1_container, text="PLAYER X",
            font=("Segoe UI", 8, "bold")
        )
        self.p1_name.pack(anchor="w")
        
        self.p1_score_lbl = tk.Label(
            self.p1_container, text="0",
            font=("Segoe UI", 20, "bold")
        )
        self.p1_score_lbl.pack(anchor="w", pady=(2, 0))
        
        # Player 2 / AI (O) Scoreboard Card
        self.p2_card = tk.Frame(self.scoreboard_frame)
        self.p2_card.pack(side="right", fill="both", expand=True, padx=(5, 0))
        
        self.p2_strip = tk.Frame(self.p2_card, height=4)
        self.p2_strip.pack(side="top", fill="x")
        
        self.p2_container = tk.Frame(self.p2_card)
        self.p2_container.pack(fill="both", expand=True, padx=10, pady=8)
        
        self.p2_name = tk.Label(
            self.p2_container, text="COMPUTER (O)",
            font=("Segoe UI", 8, "bold")
        )
        self.p2_name.pack(anchor="w")
        
        self.p2_score_lbl = tk.Label(
            self.p2_container, text="0",
            font=("Segoe UI", 20, "bold")
        )
        self.p2_score_lbl.pack(anchor="w", pady=(2, 0))
        
        # GAME BOARD CANVAS
        self.canvas = tk.Canvas(
            self.root_frame, width=360, height=360,
            highlightthickness=0, cursor="hand2"
        )
        self.canvas.pack(pady=(0, 12))
        
        # Binding canvas mouse interactions
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        self.canvas.bind("<Motion>", self.on_canvas_motion)
        self.canvas.bind("<Leave>", lambda e: self.clear_hover())
        
        # Initialize cell backplates (creating the board gap aesthetics)
        self.cell_rects = []
        for i in range(9):
            r, c = i // 3, i % 3
            x1, y1 = c * 120 + 6, r * 120 + 6
            x2, y2 = (c + 1) * 120 - 6, (r + 1) * 120 - 6
            
            rect_id = self.canvas.create_rectangle(
                x1, y1, x2, y2,
                outline="",
                tags=("cell_bg", f"cell_bg_{i}")
            )
            self.cell_rects.append(rect_id)
            
        # STATUS LAYER
        self.status_bar = tk.Frame(self.root_frame)
        self.status_bar.pack(fill="x", pady=(0, 12))
        
        self.status_label = tk.Label(
            self.status_bar, text="Player X's Turn",
            font=("Segoe UI", 11, "bold")
        )
        self.status_label.pack(fill="x")
        
        # CONTROL LAYER
        self.footer_frame = tk.Frame(self.root_frame)
        self.footer_frame.pack(fill="x")
        
        self.restart_btn = tk.Button(
            self.footer_frame, text="Next Round",
            font=("Segoe UI", 10, "bold"), bd=0, relief="flat", highlightthickness=0,
            pady=8, cursor="hand2", command=self.reset_board
        )
        self.restart_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        self.reset_btn = tk.Button(
            self.footer_frame, text="Reset Scores",
            font=("Segoe UI", 10, "bold"), bd=0, relief="flat", highlightthickness=0,
            pady=8, cursor="hand2", command=self.full_reset
        )
        self.reset_btn.pack(side="right", fill="x", expand=True, padx=(5, 0))

    # --- LOGIC & INPUTS ---

    def on_canvas_click(self, event):
        """Registers a player's move on the grid cell clicked."""
        if self.game_over or self.is_animating:
            return
            
        col = event.x // 120
        row = event.y // 120
        
        if 0 <= col <= 2 and 0 <= row <= 2:
            idx = row * 3 + col
            if self.board[idx] is None:
                self.make_move(idx)
                
    def on_canvas_motion(self, event):
        """Updates board hover states as the user's cursor moves across cells."""
        if self.game_over or self.is_animating:
            self.clear_hover()
            return
            
        col = event.x // 120
        row = event.y // 120
        
        if 0 <= col <= 2 and 0 <= row <= 2:
            idx = row * 3 + col
            if self.board[idx] is None:
                self.set_hover(idx)
            else:
                self.clear_hover()
        else:
            self.clear_hover()
            
    def set_hover(self, idx):
        """Highlights a grid cell background when hovered."""
        if self.hovered_idx == idx:
            return
        self.clear_hover()
        self.hovered_idx = idx
        theme = THEMES[self.current_theme]
        self.canvas.itemconfig(self.cell_rects[idx], fill=theme["cell_hover"])
        
    def clear_hover(self):
        """Clears the currently highlighted cell hover background."""
        if self.hovered_idx is not None:
            theme = THEMES[self.current_theme]
            self.canvas.itemconfig(self.cell_rects[self.hovered_idx], fill=theme["cell_bg"])
            self.hovered_idx = None
            
    def make_move(self, idx):
        """Updates game state at the index and starts drawing player token."""
        self.clear_hover()
        self.board[idx] = self.current_player
        self.is_animating = True
        
        if self.current_player == 'X':
            self.animate_x(idx)
        else:
            self.animate_o(idx)
            
    def finish_move(self):
        """Updates win/draw logic after symbol animations finish."""
        winner, combo = self.check_winner(self.board)
        if winner:
            self.game_over = True
            self.winning_combo = combo
            if winner == 'Draw':
                self.scores['Draw'] += 1
                theme = THEMES[self.current_theme]
                self.status_label.config(text="It's a Tie!", fg=theme["text"])
                self.is_animating = False
            else:
                self.scores[winner] += 1
                theme = THEMES[self.current_theme]
                winner_title = f"Player {winner} Wins!" if not (self.game_mode == "PvAI" and winner == "O") else "Computer Wins!"
                winner_color = theme["color_x"] if winner == "X" else theme["color_o"]
                self.status_label.config(text=winner_title, fg=winner_color)
                
                # Draw the victory path animation
                self.animate_winning_line(combo)
                
            self.update_score_labels()
            self.update_scoreboard_indicators()
        else:
            # Turn shifts
            self.current_player = 'O' if self.current_player == 'X' else 'X'
            self.update_scoreboard_indicators()
            self.update_status_style()
            
            # Queue computer move if VS Computer mode is active
            if self.game_mode == "PvAI" and self.current_player == 'O':
                self.is_animating = True
                self.root.after(400, self.make_ai_move)
            else:
                self.is_animating = False
                
    def make_ai_move(self):
        """Selects AI action index based on difficulty and launches drawing."""
        if self.game_over:
            return
            
        empty_cells = [i for i, val in enumerate(self.board) if val is None]
        if not empty_cells:
            return
            
        if self.difficulty == "Easy":
            # 80% random mistakes, 20% optimal choice
            if random.random() < 0.8:
                ai_idx = random.choice(empty_cells)
            else:
                ai_idx = self.get_best_move()
        elif self.difficulty == "Medium":
            # 40% random mistakes, 60% optimal choice
            if random.random() < 0.4:
                ai_idx = random.choice(empty_cells)
            else:
                ai_idx = self.get_best_move()
        else:  # Expert
            # 100% optimal minimax logic
            ai_idx = self.get_best_move()
            
        if ai_idx is None:
            ai_idx = random.choice(empty_cells)
            
        self.board[ai_idx] = 'O'
        self.animate_o(ai_idx)
        
    def check_winner(self, board):
        """Scans the board state for win lines or draws."""
        combos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8], # horizontal rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8], # vertical columns
            [0, 4, 8], [2, 4, 6]             # diagonals
        ]
        for combo in combos:
            if board[combo[0]] is not None and board[combo[0]] == board[combo[1]] == board[combo[2]]:
                return board[combo[0]], combo
        if all(cell is not None for cell in board):
            return "Draw", None
        return None, None
        
    # --- MINIMAX CORE ---
    
    def get_best_move(self):
        """Root minimax scan to choose the absolute best game index."""
        best_score = -float('inf')
        best_move = None
        temp_board = list(self.board)
        
        for i in range(9):
            if temp_board[i] is None:
                temp_board[i] = 'O'
                score = self.minimax(temp_board, 0, False)
                temp_board[i] = None
                if score > best_score:
                    best_score = score
                    best_move = i
        return best_move
        
    def minimax(self, board, depth, is_maximizing):
        """Recursive minimax scoring solver."""
        winner, _ = self.check_winner(board)
        if winner == 'O':
            return 10 - depth
        if winner == 'X':
            return depth - 10
        if winner == 'Draw':
            return 0
            
        if is_maximizing:
            best_score = -float('inf')
            for i in range(9):
                if board[i] is None:
                    board[i] = 'O'
                    score = self.minimax(board, depth + 1, False)
                    board[i] = None
                    best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for i in range(9):
                if board[i] is None:
                    board[i] = 'X'
                    score = self.minimax(board, depth + 1, True)
                    board[i] = None
                    best_score = min(score, best_score)
            return best_score

    # --- CANVAS GRAPHIC ANIMATIONS ---

    def animate_x(self, cell_idx, step=0):
        """Draws the X player symbol in a cell over several frame steps."""
        r, c = cell_idx // 3, cell_idx % 3
        pad = 32
        x1, y1 = c * 120 + pad, r * 120 + pad
        x2, y2 = (c + 1) * 120 - pad, (r + 1) * 120 - pad
        
        total_steps = 8
        half_steps = total_steps // 2
        theme = THEMES[self.current_theme]
        color = theme["color_x"]
        
        # Clear previous frame step lines
        self.canvas.delete(f"anim_{cell_idx}")
        
        if step <= half_steps:
            # Drawing the first diagonal leg
            t = step / half_steps
            cur_x = x1 + (x2 - x1) * t
            cur_y = y1 + (y2 - y1) * t
            self.canvas.create_line(
                x1, y1, cur_x, cur_y, width=8, fill=color, capstyle="round",
                tags=(f"anim_{cell_idx}", "symbol")
            )
        else:
            # First diagonal leg is done, drawing the second
            self.canvas.create_line(
                x1, y1, x2, y2, width=8, fill=color, capstyle="round",
                tags=(f"anim_{cell_idx}", "symbol")
            )
            t = (step - half_steps) / half_steps
            cur_x = x2 - (x2 - x1) * t
            cur_y = y1 + (y2 - y1) * t
            self.canvas.create_line(
                x2, y1, cur_x, cur_y, width=8, fill=color, capstyle="round",
                tags=(f"anim_{cell_idx}", "symbol")
            )
            
        if step < total_steps:
            self.root.after(16, lambda: self.animate_x(cell_idx, step + 1))
        else:
            # Redraw finalized shapes with permanent symbol tags
            self.canvas.delete(f"anim_{cell_idx}")
            self.canvas.create_line(
                x1, y1, x2, y2, width=8, fill=color, capstyle="round",
                tags=("symbol", "symbol_x", f"symbol_{cell_idx}")
            )
            self.canvas.create_line(
                x2, y1, x1, y2, width=8, fill=color, capstyle="round",
                tags=("symbol", "symbol_x", f"symbol_{cell_idx}")
            )
            self.finish_move()
            
    def animate_o(self, cell_idx, step=0):
        """Draws the O player symbol (increasing circular arc) over frame steps."""
        r, c = cell_idx // 3, cell_idx % 3
        pad = 32
        x1, y1 = c * 120 + pad, r * 120 + pad
        x2, y2 = (c + 1) * 120 - pad, (r + 1) * 120 - pad
        
        total_steps = 10
        theme = THEMES[self.current_theme]
        color = theme["color_o"]
        
        self.canvas.delete(f"anim_{cell_idx}")
        
        angle = (step / total_steps) * 360
        if angle > 0:
            self.canvas.create_arc(
                x1, y1, x2, y2, start=0, extent=angle, style="arc",
                outline=color, width=8, tags=(f"anim_{cell_idx}", "symbol")
            )
            
        if step < total_steps:
            self.root.after(16, lambda: self.animate_o(cell_idx, step + 1))
        else:
            self.canvas.delete(f"anim_{cell_idx}")
            # Finalize using 359.9 to avoid Tkinter drawing an empty circle (360 can sometimes hide)
            self.canvas.create_arc(
                x1, y1, x2, y2, start=0, extent=359.9, style="arc",
                outline=color, width=8, tags=("symbol", "symbol_o", f"symbol_{cell_idx}")
            )
            self.finish_move()
            
    def animate_winning_line(self, combo, step=0):
        """Animates a victory line connecting the center of the three winning cells."""
        start_idx = combo[0]
        end_idx = combo[2]
        
        r1, c1 = start_idx // 3, start_idx % 3
        r2, c2 = end_idx // 3, end_idx % 3
        
        x1, y1 = c1 * 120 + 60, r1 * 120 + 60
        x2, y2 = c2 * 120 + 60, r2 * 120 + 60
        
        # Extend the winning line ends slightly beyond cell centers for premium look
        dx = x2 - x1
        dy = y2 - y1
        dist = (dx**2 + dy**2)**0.5
        if dist > 0:
            scale = 35 / dist
            x1_ext = x1 - dx * scale
            y1_ext = y1 - dy * scale
            x2_ext = x2 + dx * scale
            y2_ext = y2 + dy * scale
        else:
            x1_ext, y1_ext, x2_ext, y2_ext = x1, y1, x2, y2
            
        total_steps = 12
        theme = THEMES[self.current_theme]
        color = theme["color_win"]
        
        self.canvas.delete("winning_line")
        
        t = step / total_steps
        cur_x = x1_ext + (x2_ext - x1_ext) * t
        cur_y = y1_ext + (y2_ext - y1_ext) * t
        
        self.canvas.create_line(
            x1_ext, y1_ext, cur_x, cur_y,
            width=10, fill=color, capstyle="round",
            tags="winning_line"
        )
        
        if step < total_steps:
            self.root.after(16, lambda: self.animate_winning_line(combo, step + 1))
        else:
            # End of winning line animation, unlock board interaction states
            self.is_animating = False

    # --- UI STATE & THEME UPDATES ---

    def toggle_theme(self):
        """Switches the theme index and updates colors for all widgets instantly."""
        if self.current_theme == "dark":
            self.current_theme = "light"
            self.theme_btn.config(text="☀️ Light")
        else:
            self.current_theme = "dark"
            self.theme_btn.config(text="🌙 Dark")
        self.apply_theme()
        
    def change_mode(self, mode):
        """Toggles PvP vs PvAI game modes and resets the current boards and scores."""
        if self.game_mode == mode:
            return
        self.game_mode = mode
        
        # Reset score history
        self.scores = {"X": 0, "O": 0, "Draw": 0}
        self.update_score_labels()
        
        # Update name text headers
        self.p1_name.config(text="PLAYER X")
        self.p2_name.config(text="COMPUTER (O)" if mode == "PvAI" else "PLAYER O (O)")
        
        # Show/Hide Difficulty buttons
        if mode == "PvAI":
            self.diff_frame.pack(fill="x", pady=(0, 8))
        else:
            self.diff_frame.pack_forget()
            
        self.adjust_window_height()
        self.full_reset_board_state()
        self.apply_theme()
        
    def change_difficulty(self, diff):
        """Switches active difficulty values."""
        if self.difficulty == diff:
            return
        self.difficulty = diff
        self.apply_theme()
        
    def adjust_window_height(self):
        """Grows/Shrinks window height depending on settings controls visibility."""
        w = 420
        h = 690 if self.game_mode == "PvAI" else 640
        
        if self.root.winfo_exists():
            x = self.root.winfo_x()
            y = self.root.winfo_y()
            if x > -30000 and y > -30000:
                self.root.geometry(f"{w}x{h}+{x}+{y}")
            else:
                self.root.geometry(f"{w}x{h}")
                
    def reset_board(self):
        """Clears the board grid and alternates the starting turn player."""
        if self.is_animating:
            return
            
        self.board = [None] * 9
        self.canvas.delete("symbol")
        self.canvas.delete("winning_line")
        
        # Alternate turn starts
        self.starting_player = "O" if self.starting_player == "X" else "X"
        self.current_player = self.starting_player
        self.game_over = False
        self.winning_combo = None
        self.is_animating = False
        self.clear_hover()
        
        self.update_scoreboard_indicators()
        self.update_status_style()
        
        # If VS computer, queue immediate AI moves if O goes first
        if self.game_mode == "PvAI" and self.current_player == 'O':
            self.is_animating = True
            self.root.after(500, self.make_ai_move)
            
    def full_reset(self):
        """Clears current session scores and resets board starts."""
        if self.is_animating:
            return
            
        self.scores = {"X": 0, "O": 0, "Draw": 0}
        self.update_score_labels()
        
        self.starting_player = "X"
        self.current_player = "X"
        self.board = [None] * 9
        self.canvas.delete("symbol")
        self.canvas.delete("winning_line")
        self.game_over = False
        self.winning_combo = None
        self.is_animating = False
        self.clear_hover()
        
        self.update_scoreboard_indicators()
        self.update_status_style()
        
    def full_reset_board_state(self):
        """Clears grid boards and forces first turn back to X (without resetting score)."""
        self.board = [None] * 9
        self.canvas.delete("symbol")
        self.canvas.delete("winning_line")
        self.starting_player = "X"
        self.current_player = "X"
        self.game_over = False
        self.winning_combo = None
        self.is_animating = False
        self.clear_hover()
        
    def update_score_labels(self):
        """Refreshes text values on scoreboard display labels."""
        self.p1_score_lbl.config(text=str(self.scores['X']))
        self.p2_score_lbl.config(text=str(self.scores['O']))
        
    def update_scoreboard_indicators(self):
        """Updates active indicator color strip atop Player cards."""
        theme = THEMES[self.current_theme]
        if self.game_over:
            self.p1_strip.config(bg=theme["card_bg"])
            self.p2_strip.config(bg=theme["card_bg"])
        elif self.current_player == 'X':
            self.p1_strip.config(bg=theme["color_x"])
            self.p2_strip.config(bg=theme["card_bg"])
        else:
            self.p2_strip.config(bg=theme["color_o"])
            self.p1_strip.config(bg=theme["card_bg"])
            
    def update_status_style(self):
        """Refreshes status label color and message."""
        theme = THEMES[self.current_theme]
        if self.game_over:
            winner, _ = self.check_winner(self.board)
            if winner == 'X':
                self.status_label.config(text="Player X Wins!", fg=theme["color_x"])
            elif winner == 'O':
                if self.game_mode == "PvAI":
                    self.status_label.config(text="Computer Wins!", fg=theme["color_o"])
                else:
                    self.status_label.config(text="Player O Wins!", fg=theme["color_o"])
            else:
                self.status_label.config(text="It's a Tie!", fg=theme["text"])
        else:
            if self.current_player == 'X':
                self.status_label.config(text="Player X's Turn", fg=theme["color_x"])
            else:
                if self.game_mode == "PvAI":
                    self.status_label.config(text="Computer is thinking...", fg=theme["color_o"])
                else:
                    self.status_label.config(text="Player O's Turn", fg=theme["color_o"])
                    
    def update_mode_buttons_style(self):
        """Sets active/inactive styles for mode selection segmented control."""
        theme = THEMES[self.current_theme]
        
        # Local 2 Player button style
        if self.game_mode == "PvP":
            self.btn_pvp.config(
                bg=theme["color_o"], fg=theme["bg"] if self.current_theme == "dark" else "#FFFFFF",
                activebackground=theme["color_o"]
            )
            self.btn_pvp.unbind("<Enter>")
            self.btn_pvp.unbind("<Leave>")
        else:
            self.btn_pvp.config(
                bg=theme["card_bg"], fg=theme["text"],
                activebackground=theme["btn_hover"]
            )
            bind_hover(self.btn_pvp, theme["btn_hover"], theme["card_bg"])
            
        # VS Computer button style
        if self.game_mode == "PvAI":
            self.btn_pvai.config(
                bg=theme["color_o"], fg=theme["bg"] if self.current_theme == "dark" else "#FFFFFF",
                activebackground=theme["color_o"]
            )
            self.btn_pvai.unbind("<Enter>")
            self.btn_pvai.unbind("<Leave>")
        else:
            self.btn_pvai.config(
                bg=theme["card_bg"], fg=theme["text"],
                activebackground=theme["btn_hover"]
            )
            bind_hover(self.btn_pvai, theme["btn_hover"], theme["card_bg"])
            
    def update_difficulty_buttons_style(self):
        """Sets active/inactive styles for difficulty segmented control."""
        theme = THEMES[self.current_theme]
        diffs = ["Easy", "Medium", "Expert"]
        buttons = [self.btn_easy, self.btn_med, self.btn_exp]
        
        for diff, btn in zip(diffs, buttons):
            if self.difficulty == diff:
                btn.config(
                    bg=theme["color_win"], fg=theme["bg"] if self.current_theme == "dark" else "#FFFFFF",
                    activebackground=theme["color_win"]
                )
                btn.unbind("<Enter>")
                btn.unbind("<Leave>")
            else:
                btn.config(
                    bg=theme["card_bg"], fg=theme["text"],
                    activebackground=theme["btn_hover"]
                )
                bind_hover(btn, theme["btn_hover"], theme["card_bg"])
                
    def apply_theme(self):
        """Applies colors matching the active theme to all window widgets."""
        theme = THEMES[self.current_theme]
        
        # Base container
        self.root.config(bg=theme["bg"])
        self.root_frame.config(bg=theme["bg"])
        
        # Header Layer
        self.header_frame.config(bg=theme["bg"])
        self.title_label.config(bg=theme["bg"], fg=theme["text"])
        self.theme_btn.config(
            bg=theme["btn_bg"], fg=theme["btn_fg"],
            activebackground=theme["btn_hover"], activeforeground=theme["text"]
        )
        bind_hover(self.theme_btn, theme["btn_hover"], theme["btn_bg"])
        
        # Settings Layer
        self.settings_frame.config(bg=theme["bg"])
        self.mode_frame.config(bg=theme["bg"])
        self.diff_frame.config(bg=theme["bg"])
        
        self.update_mode_buttons_style()
        self.update_difficulty_buttons_style()
        
        # Scoreboard Cards
        self.scoreboard_frame.config(bg=theme["bg"])
        self.p1_card.config(bg=theme["card_bg"])
        self.p2_card.config(bg=theme["card_bg"])
        self.p1_container.config(bg=theme["card_bg"])
        self.p2_container.config(bg=theme["card_bg"])
        
        self.p1_name.config(bg=theme["card_bg"], fg=theme["text_muted"])
        self.p1_score_lbl.config(bg=theme["card_bg"], fg=theme["text"])
        
        self.p2_name.config(bg=theme["card_bg"], fg=theme["text_muted"])
        self.p2_score_lbl.config(bg=theme["card_bg"], fg=theme["text"])
        
        self.update_scoreboard_indicators()
        
        # Board Canvas background
        self.canvas.config(bg=theme["bg"])
        
        # Grid cell background shapes
        for i in range(9):
            fill_color = theme["cell_hover"] if self.hovered_idx == i else theme["cell_bg"]
            self.canvas.itemconfig(self.cell_rects[i], fill=fill_color)
            
        # Re-color active icons on board
        self.canvas.itemconfig("symbol_x", fill=theme["color_x"])
        self.canvas.itemconfig("symbol_o", outline=theme["color_o"])
        
        # Re-color victory lines
        if self.game_over and self.winning_combo:
            self.canvas.itemconfig("winning_line", fill=theme["color_win"])
            
        # Status Bar Layer
        self.status_bar.config(bg=theme["bg"])
        self.update_status_style()
        
        # Control Buttons Layer
        self.footer_frame.config(bg=theme["bg"])
        self.restart_btn.config(
            bg=theme["btn_bg"], fg=theme["btn_fg"],
            activebackground=theme["btn_hover"], activeforeground=theme["text"]
        )
        bind_hover(self.restart_btn, theme["btn_hover"], theme["btn_bg"])
        
        self.reset_btn.config(
            bg=theme["btn_bg"], fg=theme["btn_fg"],
            activebackground=theme["btn_hover"], activeforeground=theme["text"]
        )
        bind_hover(self.reset_btn, theme["btn_hover"], theme["btn_bg"])

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeApp(root)
    root.mainloop()
