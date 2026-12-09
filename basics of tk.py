import tkinter as tk
from tkinter import ttk

def button_func():
    #get the content of the entry
    entry_text = Entry.get()

    #update the label
    #Label.config(text = "some other text")
    Label["text"] = Entry.get()
    Entry["state"] = "disabled"

def newButton_func():
    Label["text"] = "some text"
    Entry["state"] = "enabled"

#window
window = tk.Tk()
window.title("getting and setting widgets")

#widgets
Label = ttk.Label(window, text = "Some text")
Label.pack()

Entry = ttk.Entry(window)
Entry.pack()

Button = ttk.Button(window, text = "click me!", command = button_func)
Button.pack()

newButton = ttk.Button(window, text = "no, click me!", command = newButton_func)
newButton.pack()

#run
window.mainloop()