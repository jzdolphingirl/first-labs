import tkinter as tk
from tkinter import ttk

#setup
window = tk.Tk()
window.title("buttons")
window.geometry("600x400")

# button
def button_func():
    print("a basic button")
    print(radio_var.get())

button_string = tk.StringVar(value = "a button with string var")
button = ttk.Button(window, text = "a simple button", command = button_func, textvariable = button_string)
button.pack()

# checkbutton
check_var = tk.IntVar()
check = ttk.Checkbutton(window, 
                        text = "checkbox 1", 
                        command = lambda:print(check_var.get()), 
                        variable = check_var, 
                        onvalue = 10, 
                        offvalue = 5)
check.pack()

#radio buttons
radio_var = tk.StringVar()
radio1 = ttk.Radiobutton(window, 
                         text = "Radiobutton 1", 
                         value = "radio 1", 
                         variable = radio_var,
                         command = lambda: print(radio_var.get()))
radio1.pack()
radio2 = ttk.Radiobutton(window, text = "Radiobutton 2", value = 2, variable = radio_var)
radio2.pack()


exradio_var = tk.StringVar()
exradio1 = ttk.Radiobutton(window, 
                           text = "Radio A", 
                           value = "A", 
                           variable = exradio_var, 
                           command = lambda: [print(excheck_var.get()), excheck_var.set(False)])

exradio1.pack()
exradio2 = ttk.Radiobutton(window, 
                           text = "Radio B", 
                           value = "B", 
                           variable = exradio_var,
                           command = lambda: [print(excheck_var.get()), excheck_var.set(False)])
exradio2.pack()

excheck_var = tk.BooleanVar()
excheck = ttk.Checkbutton(window, 
                          text = "checkbox", 
                          command = lambda: print(exradio_var.get()),
                          variable = excheck_var)
excheck.pack()



#run
window.mainloop()