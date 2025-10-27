import tkinter as tk
from tkinter import messagebox
from scipy.stats import poisson

# Function to calculate probabilities
def calculate_probabilities():
    try:
        lam_day = float(lam_entry.get())
        days = int(days_entry.get())

        # Mean for multiple days
        lam_n_days = lam_day * days

        # (i) Exactly 2 complaints in a day
        p_exact_2 = poisson.pmf(2, lam_day)

        # (ii) More than 3 complaints in a day
        p_more_3 = 1 - poisson.cdf(3, lam_day)

        # (iii) At least 2 complaints in n-day period
        # P(X ≥ 2) = 1 - [P(0) + P(1)]
        p_atleast_2_ndays = 1 - (poisson.pmf(0, lam_n_days) + poisson.pmf(1, lam_n_days))

        # Display results
        result_text.set(
            f"Results for λ = {lam_day:.2f}, Days = {days}\n"
            f"(i) P(X = 2) in a day = {p_exact_2:.4f}\n"
            f"(ii) P(X > 3) in a day = {p_more_3:.4f}\n"
            f"(iii) P(X ≥ 2) in {days}-day period = {p_atleast_2_ndays:.4f}"
        )
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values for λ and days.")

# ---------------- UI Setup ----------------
root = tk.Tk()
root.title("Poisson Distribution Probability Calculator")
root.geometry("520x400")
root.config(bg="#f5f6fa")

# Heading Label
heading = tk.Label(
    root,
    text="Poisson Distribution Probability Calculator",
    font=("Helvetica", 14, "bold"),
    bg="#f5f6fa",
    fg="#273c75"
)
heading.pack(pady=15)

# Input Frame
frame = tk.Frame(root, bg="#f5f6fa")
frame.pack(pady=10)

# λ Input
tk.Label(frame, text="Mean (λ) complaints/day:", font=("Helvetica", 11), bg="#f5f6fa").grid(row=0, column=0, padx=10, pady=8, sticky="e")
lam_entry = tk.Entry(frame, font=("Helvetica", 11), width=10)
lam_entry.grid(row=0, column=1, padx=10, pady=8)
lam_entry.insert(0, "1.2")  # default value

# Days Input
tk.Label(frame, text="Number of days:", font=("Helvetica", 11), bg="#f5f6fa").grid(row=1, column=0, padx=10, pady=8, sticky="e")
days_entry = tk.Entry(frame, font=("Helvetica", 11), width=10)
days_entry.grid(row=1, column=1, padx=10, pady=8)
days_entry.insert(0, "5")  # default value

# Calculate Button
calc_button = tk.Button(
    root,
    text="Calculate Probabilities",
    font=("Helvetica", 11, "bold"),
    bg="#44bd32",
    fg="white",
    padx=10,
    pady=5,
    command=calculate_probabilities
)
calc_button.pack(pady=15)

# Results Area
result_text = tk.StringVar()
result_label = tk.Label(
    root,
    textvariable=result_text,
    font=("Courier New", 11),
    bg="#f5f6fa",
    fg="#2f3640",
    justify="left"
)
result_label.pack(pady=10)

root.mainloop()
