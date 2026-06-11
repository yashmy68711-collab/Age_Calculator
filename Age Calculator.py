import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def calculate_age():
    try:
        birth_year = int(year_entry.get())

        current_year = datetime.now().year

        age = current_year - birth_year

        if age < 0:
            messagebox.showerror(
                "Error",
                "Enter a valid birth year"
            )
            return

        result_label.config(
            text=f"Your Age: {age} Years"
        )

    except:
        messagebox.showerror(
            "Error",
            "Enter a valid year"
        )

def clear_fields():
    year_entry.delete(0, tk.END)
    result_label.config(text="Enter your birth year")

window = tk.Tk()
window.title("Age Calculator")
window.geometry("400x250")

title = tk.Label(
    window,
    text="Age Calculator",
    font=("Arial", 16, "bold")
)

title.pack(pady=10)

tk.Label(
    window,
    text="Birth Year"
).pack()

year_entry = tk.Entry(window, width=25)
year_entry.pack(pady=5)

calculate_btn = tk.Button(
    window,
    text="Calculate Age",
    command=calculate_age,
    width=20
)

calculate_btn.pack(pady=10)

clear_btn = tk.Button(
    window,
    text="Clear",
    command=clear_fields,
    width=20
)

clear_btn.pack(pady=5)

result_label = tk.Label(
    window,
    text="Enter your birth year",
    font=("Arial", 12)
)

result_label.pack(pady=10)

window.mainloop()