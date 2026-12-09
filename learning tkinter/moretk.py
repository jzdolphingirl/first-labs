import tkinter as tk
from tkinter import ttk

def button_func():
    print(string_var.get())
    string_var.set("button pressed")

window = tk.Tk()
window.title("Tkinter Variables")

#tkinter variable
string_var = tk.StringVar(value = "start value")

#widgets
label = ttk.Label(window, text = "label", textvariable = string_var)
label.pack()

entry = ttk.Entry(window, textvariable = string_var)
entry.pack()

button = ttk.Button(window, text = "button", command = button_func)
button.pack()



exercise = tk.StringVar(value = "test")

firstEntry = ttk.Entry(window, textvariable = exercise)
firstEntry.pack()
secondEntry = ttk.Entry(window, textvariable = exercise)
secondEntry.pack()
firstLabel = ttk.Label(window, text = "hi", textvariable = exercise)
firstLabel.pack()


window.mainloop()