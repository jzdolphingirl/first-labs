import tkinter as tk

window = tk.Tk()
window.title("Draft")

def add_to_list(event=None):
    text = entry.get()
    if text:
        text_list.insert(tk.END, text)
        entry.delete(0, tk.END)

Leaderboard = tk.Frame(window)
Leaderboard.grid(row=0, column=0)

entry = tk.Entry(Leaderboard)
entry.grid(row=0, column=0)

entry.bind("<Return>", add_to_list)

entry_btn = tk.Button(Leaderboard, text="Add", command=add_to_list)
entry_btn.grid(row=0, column=1)

text_list=tk.Listbox(Leaderboard)
text_list.grid(row=1, column=0)

window.mainloop()