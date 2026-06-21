import tkinter as tk

# Function to update expression
def click(event):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + str(event.widget["text"]))

# Function to evaluate expression
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# Function to clear display
def clear():
    entry.delete(0, tk.END)

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("320x450")
root.resizable(False, False)

# Display
entry = tk.Entry(
    root,
    font=("Arial", 24),
    justify="right",
    bd=10
)
entry.pack(fill="both", padx=10, pady=10)

# Button frame
frame = tk.Frame(root)
frame.pack()

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
    ["C"]
]

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")

    for btn_text in row:
        btn = tk.Button(
            row_frame,
            text=btn_text,
            font=("Arial", 18),
            width=5,
            height=2
        )

        btn.pack(side="left", expand=True, fill="both", padx=2, pady=2)

        if btn_text == "=":
            btn.config(command=calculate)
        elif btn_text == "C":
            btn.config(command=clear)
        else:
            btn.bind("<Button-1>", click)

root.mainloop()