import pyttsx3
import tkinter as tk
from tkinter import messagebox

# Initialize the speech engine
engine = pyttsx3.init()

# Function to convert text to speech
def speak_text():
    text = text_entry.get("1.0", "end-1c")  # Get text from textbox
    if text.strip() == "":
        messagebox.showwarning("Warning", "Please enter some text!")
    else:
        engine.say(text)
        engine.runAndWait()

# Function to clear text
def clear_text():
    text_entry.delete("1.0", "end")

# Create GUI window
window = tk.Tk()
window.title("Text to Speech Converter")
window.geometry("400x300")
window.config(bg="#e3f2fd")

# Title label
tk.Label(window, text="🗣️ Text to Speech Converter", font=("Arial", 14, "bold"), bg="#e3f2fd").pack(pady=10)

# Textbox
text_entry = tk.Text(window, height=8, width=40, font=("Arial", 12))
text_entry.pack(pady=10)

# Buttons
tk.Button(window, text="Speak", command=speak_text, bg="#4caf50", fg="white", font=("Arial", 12, "bold")).pack(pady=5)
tk.Button(window, text="Clear", command=clear_text, bg="#f44336", fg="white", font=("Arial", 12, "bold")).pack(pady=5)

# Run the window
window.mainloop()
