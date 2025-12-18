import customtkinter as ctk
import threading
import winsound
import keyboard  # NEW: Library for global hotkeys

# Set the theme and color palette
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Window Setup ---
        self.title("Modern Timer")
        self.width = 400
        self.height = 300
        self.center_window()
        self.resizable(False, False)

        # --- Timer Logic Variables ---
        self.default_seconds = 5 * 60
        self.time_left = self.default_seconds
        self.running = False
        self.timer_loop = None

        # --- Global Keybinds ---
        # We use lambda + self.after(0, ...) to ensure the command runs 
        # on the main GUI thread, avoiding crashes.
        try:
            keyboard.add_hotkey('f11', lambda: self.after(0, self.start_timer))
            keyboard.add_hotkey('f9', lambda: self.after(0, self.reset_timer))
        except ImportError:
            print("Error: 'keyboard' library not found. Global keys won't work.")

        # --- UI Layout ---
        self.create_widgets()

    def center_window(self):
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = int((screen_width / 2) - (self.width / 2))
        y = int((screen_height / 2) - (self.height / 2))
        self.geometry(f"{self.width}x{self.height}+{x}+{y}")

    def create_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((0, 1, 2), weight=1)

        # Header
        self.label_header = ctk.CTkLabel(
            self, 
            text="Global Hotkeys: F11 (Start) / F9 (Reset)", 
            font=("Roboto Medium", 12), 
            text_color="gray"
        )
        self.label_header.grid(row=0, column=0, pady=(20, 0), sticky="s")

        # Timer Display
        self.label_time = ctk.CTkLabel(
            self, 
            text=self.format_time(self.time_left), 
            font=("Roboto", 80, "bold"),
            text_color="white"
        )
        self.label_time.grid(row=1, column=0, pady=(0, 20))

        # Button Frame
        self.button_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.button_frame.grid(row=2, column=0, pady=20)

        # Start Button
        self.btn_start = ctk.CTkButton(
            self.button_frame, 
            text="START (F11)", 
            command=self.start_timer,
            width=120,
            height=40,
            font=("Roboto", 14, "bold"),
            fg_color="#1f6aa5", 
            hover_color="#144870"
        )
        self.btn_start.grid(row=0, column=0, padx=10)

        # Reset Button
        self.btn_reset = ctk.CTkButton(
            self.button_frame, 
            text="RESET (F9)", 
            command=self.reset_timer,
            width=120,
            height=40,
            font=("Roboto", 14, "bold"),
            fg_color="#c0392b",
            hover_color="#962d22"
        )
        self.btn_reset.grid(row=0, column=1, padx=10)

    def format_time(self, seconds):
        mins, secs = divmod(seconds, 60)
        return f"{mins:02d}:{secs:02d}"

    def play_tick(self):
        """Plays a sound on a background thread"""
        def _sound():
            try:
                # Frequency 1500Hz, Duration 50ms
                winsound.Beep(1500, 50) 
            except Exception:
                pass
        
        threading.Thread(target=_sound, daemon=True).start()

    def start_timer(self):
        if not self.running:
            self.running = True
            # Disable start button
            self.btn_start.configure(state="disabled", fg_color="gray")
            self.count_down()

    def reset_timer(self):
        # 1. Stop previous loop
        if self.timer_loop is not None:
            self.after_cancel(self.timer_loop)
            self.timer_loop = None
            
        self.running = False
        
        # 2. Reset time
        self.time_left = self.default_seconds
        self.label_time.configure(text=self.format_time(self.time_left))
        
        # 3. Auto-start immediately
        self.start_timer()

    def count_down(self):
        if self.running:
            if self.time_left > 0:
                # UPDATED: Play sound if within last 15 seconds
                if self.time_left <= 15:
                    self.play_tick()

                self.label_time.configure(text=self.format_time(self.time_left))
                self.time_left -= 1
                
                self.timer_loop = self.after(1000, self.count_down)
            else:
                # Timer Finished
                self.label_time.configure(text="00:00")
                self.running = False
                self.timer_loop = None
                
if __name__ == "__main__":
    app = App()
    app.mainloop()