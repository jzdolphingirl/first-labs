import tkinter as tk
from tkinter import ttk

def button_func():
    print("hello")

#create a window
window = tk.Tk()
window.title("Window and Widgets")
window.geometry("800x500")

#create text - multi-line text input
text = tk.Text(window)
text.pack() #pack places it on the middle top

##ttk label - text
label = ttk.Label(window, text = "This is a test")
label.pack()

#ttk entry - single line of text input
entry = ttk.Entry(window)
entry.pack()

#ttk button
button = ttk.Button(window, text = "a button", command = button_func)
button.pack()

#add one more text label and a button with a function that prints "hello"
#the label should say my label
label1 = ttk.Label(window, text="my label")
label1.pack()
button1 = ttk.Button(window, text="Click me to print hello", command = button_func)
button1.pack()

#run
window.mainloop()