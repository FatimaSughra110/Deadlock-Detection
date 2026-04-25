import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageDraw, ImageTk

class DeadlockDetectiveGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Deadlock Detective Game")
        self.root.geometry("700x680")
        self.root.config(bg="#1d3557")  # Background color

        # Initialize game data
        self.level = 1
        self.score = 0
        self.setup_level()

       
    def setup_level(self):
        """Set up the game level's processes, resources, and requirements."""
        base_resources = self.level + 2  # Resources grow with levels
        self.processes = [f"P{i+1}" for i in range(self.level + 2)]  # More processes per level
        self.resources = {f"R{i+1}": base_resources for i in range(3)}
        self.max_requirements = {
            p: {r: base_resources // 2 + i for i, r in enumerate(self.resources)} for p in self.processes
        }
        self.allocated = {p: {r: 0 for r in self.resources} for p in self.processes}
        self.available_resources = self.resources.copy()

    
    def show_instructions(self):
        """Display game instructions."""
        messagebox.showinfo(
            "Instructions",
            "1. Allocate resources to processes without causing deadlock.\n"
            "2. Each level increases complexity.\n"
            "3. Earn points for successful requests.\n"
            "4. Reach the target score to advance levels!"
        )

    def start_game(self):
        """Start the game."""
        self.clear_frame()
        self.create_game_ui()

    def create_game_ui(self):
        """Create the game interface."""
        # Title and Progress
        tk.Label(self.root, text=f"Level {self.level}", font=("Rockwell", 18, "bold"), fg="#f1faee", bg="#1d3557").pack(pady=10)
        self.progress_bar = ttk.Progressbar(self.root, orient="horizontal", length=500, mode="determinate", maximum=100)
        self.progress_bar.pack(pady=10)

        # Display Resources
        self.resource_frame = tk.Frame(self.root, bg="#1d3557")
        self.resource_frame.pack(pady=10)
        tk.Label(self.resource_frame, text="Available Resources:", font=("Rockwell", 16, "bold"), fg="#f1faee", bg="#1d3557").grid(row=0, column=0, columnspan=2)
        self.resource_display = tk.Label(self.resource_frame, text=self.get_resource_display(), font=("Times New Roman", 12), fg="#f1faee", bg="#1d3557")
        self.resource_display.grid(row=1, column=0, columnspan=2)

        # Current Allocations
        tk.Label(self.root, text="Current Allocations:", font=("Rockwell", 16, "bold"), fg="#f1faee", bg="#1d3557").pack()
        self.allocation_display = tk.Label(self.root, text=self.get_allocation_display(), font=("Times New Roman", 12), fg="#f1faee", bg="#1d3557")
        self.allocation_display.pack()

        # Request Section
        self.request_frame = tk.Frame(self.root, bg="#1d3557")
        self.request_frame.pack(pady=20)
        tk.Label(self.request_frame, text="Submit Resource Request:", font=("Rockwell", 16, "bold"), fg="#f1faee", bg="#1d3557").grid(row=0, column=0, columnspan=2, pady=5)

        tk.Label(self.request_frame, text="Select Process:", fg="#f1faee", bg="#1d3557").grid(row=1, column=0, pady=5)
        self.process_var = tk.StringVar(value=self.processes[0])
        tk.OptionMenu(self.request_frame, self.process_var, *self.processes).grid(row=1, column=1, pady=5)

        self.request_entries = {}
        for i, resource in enumerate(self.resources):
            tk.Label(self.request_frame, text=f"Request {resource}:", fg="#f1faee", bg="#1d3557").grid(row=2+i, column=0, pady=5)
            entry = tk.Entry(self.request_frame)
            entry.grid(row=2+i, column=1, pady=5)
            self.request_entries[resource] = entry

        # Buttons
        tk.Button(self.root, text="Submit Request", font=("Showcard Gothic", 10),command=self.process_request, bg="#457b9d", fg="#f1faee").pack(pady=5)
        tk.Button(self.root, text="Hint", font=("Showcard Gothic", 10),command=self.show_hint, bg="#457b9d", fg="#f1faee").pack(pady=5)
        tk.Button(self.root, text="Game Instruction", font=("Showcard Gothic", 10),command=self.show_instructions, bg="#457b9d", fg="#f1faee").pack(pady=5)
        tk.Button(root, text="Quit Game", font=("Showcard Gothic", 10), command=root.quit, bg="#e63946", fg="#f1faee").pack(pady=10)

    def clear_frame(self):
        """Clear the current frame."""
        for widget in self.root.winfo_children():
            widget.destroy()

    def get_resource_display(self):
        """Return formatted available resources."""
        return ", ".join(f"{r}: {self.available_resources[r]}" for r in self.resources)

    def get_allocation_display(self):
        """Return formatted current allocations."""
        display = ""
        for p in self.processes:
            allocations = ", ".join(f"{r}: {self.allocated[p][r]}" for r in self.resources)
            display += f"{p}: {allocations}\n"
        return display

    def process_request(self):
        """Handle a resource request."""
        process = self.process_var.get()
        request = {r: int(self.request_entries[r].get()) if self.request_entries[r].get().isdigit() else 0 for r in self.resources}

        # Check and allocate resources
        if all(request[r] <= self.available_resources[r] for r in self.resources):
            for r in self.resources:
                self.available_resources[r] -= request[r]
                self.allocated[process][r] += request[r]

            if self.is_safe_state():
                self.score += 10
                messagebox.showinfo("Safe State", "Request granted! +10 points!")
                if self.score >= self.level * 30:
                    self.level_up()
            else:
                messagebox.showwarning("Unsafe State", "Request leads to deadlock! Rolling back.")
                for r in self.resources:
                    self.available_resources[r] += request[r]
                    self.allocated[process][r] -= request[r]
        else:
            messagebox.showerror("Error", "Request exceeds available resources.")

        self.update_display()

    def is_safe_state(self):
        """Check for system safety."""
        work = self.available_resources.copy()
        finish = {p: False for p in self.processes}

        for _ in self.processes:
            for p in self.processes:
                if not finish[p] and all(self.max_requirements[p][r] - self.allocated[p][r] <= work[r] for r in self.resources):
                    for r in self.resources:
                        work[r] += self.allocated[p][r]
                    finish[p] = True

        return all(finish.values())

    def level_up(self):
        """Handle level progression."""
        self.level += 1
        self.score = 0
        self.setup_level()
        messagebox.showinfo("Level Up!", f"Welcome to Level {self.level}!")
        self.start_game()

    def update_display(self):
        """Update resource and allocation displays."""
        self.resource_display.config(text=self.get_resource_display())
        self.allocation_display.config(text=self.get_allocation_display())
        self.progress_bar["value"] = min(self.score / (self.level * 30) * 100, 100)

    def show_hint(self):
        """Display a hint."""
        messagebox.showinfo("Hint", "Grant requests only if they don't lead to deadlock!")

class DeadlockIdentificationGame:
    def __init__(self, root):
        self.root = root
        self.current_level = 0
        self.correct_answers = [True, True, False]  # Example answers
        self.image_label = None

        self.setup_ui()
        self.update_level()

    def setup_ui(self):
        """Set up the UI components for the game."""
        self.root.title("Deadlock Identification Game")
        self.root.geometry("500x500")
        self.root.configure(bg="#1d3557")

        self.question_label = tk.Label(
            self.root, text="", font=("Times New Roman", 14), bg="#1d3557", fg="#f1faee"
        )
        self.question_label.pack(pady=10)

        self.image_label = tk.Label(self.root, bg="#1d3557")
        self.image_label.pack(pady=10)

        self.button_frame = tk.Frame(self.root, bg="#1d3557")
        self.button_frame.pack(pady=20)

        self.yes_button = tk.Button(
            self.button_frame,
            text="Deadlock",
            font=("Times New Roman", 14),
            bg="red",
            fg="#f1faee",
            command=lambda: self.check_answer(True),
        )
        self.yes_button.grid(row=0, column=0, padx=20)

        self.no_button = tk.Button(
            self.button_frame,
            text="No Deadlock",
            font=("Times New Roman", 14),
            bg="red",
            fg="#f1faee",
            command=lambda: self.check_answer(False),
        )
        self.no_button.grid(row=0, column=1, padx=20)


    def generate_image(self, level):
        width, height = 300, 300
        image = Image.new("RGB", (width, height), "white")
        draw = ImageDraw.Draw(image)

        if level == 0:
            draw.ellipse((50, 50, 100, 100), fill="lightblue", outline="black")  # P1
            draw.text((65, 65), "P1", fill="black")
            draw.ellipse((200, 50, 250, 100), fill="lightblue", outline="black")  # P2
            draw.text((215, 65), "P2", fill="black")

            draw.rectangle((50, 150, 100, 200), fill="lightgrey", outline="black")  # R1
            draw.text((65, 165), "R1", fill="black")
            draw.rectangle((200, 150, 250, 200), fill="lightgrey", outline="black")  # R2
            draw.text((215, 165), "R2", fill="black")

            draw.line((75, 100, 75, 150), fill="black", width=2)  # P1 to R1 (request)
            draw.polygon([(70, 145), (75, 150), (80, 145)], fill="black")
            draw.line((75, 150, 225, 150), fill="black", width=2)  # R1 to P2 (request)
            draw.polygon([(220, 145), (225, 150), (230, 145)], fill="black")
            draw.line((225, 100, 225, 150), fill="black", width=2)  # P2 to R2 (request)
            draw.polygon([(220, 145), (225, 150), (230, 145)], fill="black")
            draw.line((75, 100, 225, 100), fill="black", width=2)  # P1 to R2 (request)
            draw.polygon([(220, 95), (225, 100), (230, 95)], fill="black")
        
        elif level == 1:  
            draw.ellipse((50, 50, 100, 100), fill="lightblue", outline="black")  # P1
            draw.text((65, 65), "P1", fill="black")
            draw.ellipse((200, 50, 250, 100), fill="lightblue", outline="black")  # P2
            draw.text((215, 65), "P2", fill="black")
            draw.ellipse((50, 250, 100, 300), fill="lightblue", outline="black")  # P3
            draw.text((65, 265), "P3", fill="black")

            draw.rectangle((50, 150, 100, 200), fill="lightgrey", outline="black")  # R1
            draw.text((65, 165), "R1", fill="black")
            draw.rectangle((200, 150, 250, 200), fill="lightgrey", outline="black")  # R2
            draw.text((215, 165), "R2", fill="black")

            draw.line((75, 100, 75, 150), fill="black", width=2)  # P1 to R1 (allocated)
            draw.polygon([(70, 145), (75, 150), (80, 145)], fill="black")
            draw.line((75, 100, 225, 100), fill="black", width=2)  # P1 to R2 (request)
            draw.polygon([(220, 95), (225, 100), (220, 105)], fill="black")
            draw.line((225, 100, 75, 150), fill="black", width=2)  # P2 to R1 (request)
            draw.polygon([(70, 145), (75, 150), (80, 145)], fill="black")
            draw.line((225, 150, 225, 100), fill="black", width=2)  # R2 to P2 (allocated)
            draw.polygon([(220, 105), (225, 100), (230, 105)], fill="black")
            draw.line((225, 150, 75, 250), fill="black", width=2)  # R2 to P3 (request)
            draw.polygon([(70, 245), (75, 250), (80, 245)], fill="black")

        elif level == 2:
            draw.ellipse((50, 50, 100, 100), fill="lightblue", outline="black")  # P1
            draw.text((65, 65), "P1", fill="black")
            draw.ellipse((200, 50, 250, 100), fill="lightblue", outline="black")  # P2
            draw.text((215, 65), "P2", fill="black")
            draw.ellipse((50, 250, 100, 300), fill="lightblue", outline="black")  # P3 (moved below R1)
            draw.text((65, 265), "P3", fill="black")

            draw.rectangle((50, 150, 100, 200), fill="lightgrey", outline="black")  # R1
            draw.text((65, 165), "R1", fill="black")
            draw.rectangle((200, 150, 250, 200), fill="lightgrey", outline="black")  # R2
            draw.text((215, 165), "R2", fill="black")
            draw.rectangle((125, 50, 175, 100), fill="lightgrey", outline="black")  # R3
            draw.text((140, 65), "R3", fill="black")

            draw.line((100, 75, 125, 75), fill="black", width=2)  # P1 to R3
            draw.polygon([(120, 70), (125, 75), (120, 80)], fill="black")
            draw.line((175, 75, 200, 75), fill="black", width=2)  # R3 to P2
            draw.polygon([(195, 70), (200, 75), (195, 80)], fill="black")
            draw.line((225, 200, 225, 140), fill="black", width=2)  # P2 to R2 (above R2 box)
            draw.polygon([(220, 145), (225, 140), (230, 145)], fill="black")
            draw.line((75, 250, 75, 200), fill="black", width=2)  # P3 to R1 (updated for new P3 position)
            draw.polygon([(70, 205), (75, 200), (80, 205)], fill="black")
            draw.line((75, 150, 75, 100), fill="black", width=2)  # R1 to P1
            draw.polygon([(70, 105), (75, 100), (80, 105)], fill="black")
        return image


    def update_level(self):
        image = self.generate_image(self.current_level)
        photo = ImageTk.PhotoImage(image)

        self.image_label.config(image=photo)
        self.image_label.photo = photo  # Prevent garbage collection

        self.question_label.config(
            text=f"Level {self.current_level + 1}: Does this image represent a deadlock?\nChoose your answer below:"
        )

    def check_answer(self, is_deadlock):
        if is_deadlock == self.correct_answers[self.current_level]:
            messagebox.showinfo("Result", "Correct! Moving to the next level.")
            self.current_level += 1

            if self.current_level < len(self.correct_answers):
                self.update_level()
            else:
                messagebox.showinfo("Congratulations", "You've completed all levels!")
                self.root.destroy()
        else:
            messagebox.showerror("Result", "Incorrect. Try again!")


def show_deadlock_identification_game():
    root.withdraw()  # Hide the main window
    new_window = tk.Toplevel(root)
    new_window.title("Deadlock Identification Game")
    deadlock_identification_game = DeadlockIdentificationGame(new_window)
    
    # Restore the main window when the new window is closed
    def on_closing():
        new_window.destroy()
        root.deiconify()  # Show the main window again

    new_window.protocol("WM_DELETE_WINDOW", on_closing)

def show_deadlock_detective_game():
    deadlock_game = DeadlockDetectiveGame(root)
    deadlock_game.start_game()

# Create the main home page with two buttons
root = tk.Tk()
root.title("Deadlock Game Home")
root.geometry("800x500")
root.config(bg="#1d3557")

tk.Label(root, text="DEADLOCK DETECTIVE", font=("Algerian", 35, "bold"), fg="#f1faee", bg="#1d3557").pack(pady=80)
tk.Button(root, text="Deadlock Solver", font=("Showcard Gothic", 16), command=show_deadlock_detective_game, bg="#457b9d", fg="#f1faee").pack(pady=10)
tk.Button(root, text="Deadlock Identification", font=("Showcard Gothic", 16), command=show_deadlock_identification_game, bg="#457b9d", fg="#f1faee").pack(pady=10)
tk.Button(root, text="Quit", font=("Showcard Gothic", 16), command=root.quit, bg="#e63946", fg="#f1faee").pack(pady=10)

root.mainloop()