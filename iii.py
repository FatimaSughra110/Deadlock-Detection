import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageDraw, ImageTk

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
        self.question_label = tk.Label(self.root, text="", font=("Arial", 16), bg="#1d3557", fg="#f1faee")
        self.question_label.pack(pady=10)

        self.image_label = tk.Label(self.root, bg="#1d3557")
        self.image_label.pack(pady=10)

        self.button_frame = tk.Frame(self.root, bg="#1d3557")
        self.button_frame.pack(pady=20)

        self.yes_button = tk.Button(
            self.button_frame, text="Deadlock", font=("Arial", 14), bg="#457b9d", fg="#f1faee",
            command=lambda: self.check_answer(True)
        )
        self.yes_button.grid(row=0, column=0, padx=20)

        self.no_button = tk.Button(
            self.button_frame, text="No Deadlock", font=("Arial", 14), bg="#457b9d", fg="#f1faee",
            command=lambda: self.check_answer(False)
        )
        self.no_button.grid(row=0, column=1, padx=20)

    def generate_image(self, level):
        """Generate the image for the given level."""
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

            draw.line((75, 100, 75, 150), fill="black", width=2)  # P1 to R1
            draw.polygon([(70, 145), (75, 150), (80, 145)], fill="black")
            draw.line((225, 100, 225, 150), fill="black", width=2)  # P2 to R2
            draw.polygon([(220, 145), (225, 150), (230, 145)], fill="black")
            draw.line((75, 150, 225, 150), fill="black", width=2)  # R1 to P2
            draw.polygon([(220, 145), (225, 150), (230, 145)], fill="black")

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
        """Update the game to show the current level."""
        image = self.generate_image(self.current_level)
        photo = ImageTk.PhotoImage(image)

        self.image_label.config(image=photo)
        self.image_label.photo = photo

        self.question_label.config(
            text=f"Level {self.current_level + 1}: Does this image represent a deadlock?\nChoose your answer below:"
        )

    def check_answer(self, is_deadlock):
        """Check the user's answer."""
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

# Example usage
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Deadlock Identification Game")
    root.geometry("600x600")
    root.config(bg="#1d3557")

    game = DeadlockIdentificationGame(root)

    root.mainloop()
