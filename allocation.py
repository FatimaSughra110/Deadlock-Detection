import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageDraw, ImageTk

# Function to handle the user's response
def check_answer(is_deadlock):
    global current_level  
    if is_deadlock == correct_answers[current_level]:
        messagebox.showinfo("Result", f"Correct! You are now on level {current_level + 1}.")
        
        if current_level < len(correct_answers) - 1:
            current_level += 1
            update_level()
        else:
            messagebox.showinfo("Result", "Congratulations! You've completed all levels.")
    else:
        messagebox.showerror("Result", "Incorrect. Try again!")

def generate_image(level):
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

def update_level():
    global current_level, photo
    
    # Update the image for the current level
    image = generate_image(current_level)
    photo = ImageTk.PhotoImage(image)  # Create a new photo reference

    # Update the image displayed on the window
    image_label.config(image=photo)
    image_label.photo = photo  # Keep a reference to the image to prevent garbage collection
    
    # Update the question based on the level
    question_label.config(text=f"Level {current_level + 1}: Does this image represent a deadlock?\n Choose your answer below:")
    
# Initialize the main window
# Initialize the main window
root = tk.Tk()
root.title("Deadlock Identification")

# Set the background color of the panel
root.config(bg="#1d3557")

# Initialize level and correct answers for each level
current_level = 0
correct_answers = [True, True, False] 
image = generate_image(current_level)
photo = ImageTk.PhotoImage(image)

image_label = tk.Label(root, image=photo, bg="#1d3557")
image_label.pack(pady=10)

question_label = tk.Label(root, text="Level 1: Does this image represent a deadlock? Choose your answer below:",
                          bg="#1d3557", fg="white", font=("Times New Roman", 14))
question_label.pack(pady=10)

# Buttons for user decision with specified color, font, and positioning
button_deadlock = tk.Button(root, text="Deadlock", command=lambda: check_answer(True),
                            bg="red", fg="white", font=("Times New Roman", 12))
button_deadlock.pack(side=tk.LEFT, padx=20, pady=10)

button_no_deadlock = tk.Button(root, text="No Deadlock", command=lambda: check_answer(False),
                               bg="red", fg="white", font=("Times New Roman", 12))
button_no_deadlock.pack(side=tk.RIGHT, padx=20, pady=10)

# Run the application
root.mainloop()