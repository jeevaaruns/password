import tkinter as tk
from tkinter import StringVar


def check_password_strength(password):
    
    strength = 0
    feedback = []

    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if any(char.islower() for char in password):
        strength += 1
    else:
        feedback.append("Password should include at least one lowercase letter.")

    if any(char.isupper() for char in password):
        strength += 1
    else:
        feedback.append("Password should include at least one uppercase letter.")

    if any(char.isdigit() for char in password):
        strength += 1
    else:
        feedback.append("Password should include at least one number.")

    if any(char in "!@#$%^&*()-_+=<>?/|\\{}[]~`" for char in password):
        strength += 1
    else:
        feedback.append("Password should include at least one special character.")

    return strength, feedback


def on_password_change(*args):
    password = password_var.get()
    strength, feedback = check_password_strength(password)

    strength_label.config(text=f"Strength: {['Very Weak', 'Weak', 'Moderate', 'Strong', 'Very Strong'][strength]}")
                          
    feedback_text.delete("1.0", tk.END)
    for line in feedback:
        feedback_text.insert(tk.END, f"- {line}\n")



root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x300")

password_var = StringVar()
password_var.trace("w", on_password_change)

password_label = tk.Label(root, text="Enter Password:")
password_label.pack(pady=5)

password_entry = tk.Entry(root, textvariable=password_var, show="*")
password_entry.pack(pady=5, fill="x", padx=20)

strength_label = tk.Label(root, text="Strength: ", font=("Arial", 12))
strength_label.pack(pady=10)

feedback_label = tk.Label(root, text="Suggestions:", font=("Arial", 10, "bold"))
feedback_label.pack(pady=5)

feedback_text = tk.Text(root, height=8, width=50, wrap="word")
feedback_text.pack(pady=5, padx=20)

root.mainloop()