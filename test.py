import tkinter as tk
from tkinter import ttk, messagebox
import re

root = tk.Tk()

def validate():
    last_name_entered = last_name.get()
    regex = r'^\l[A-Z]+\l[a-z]$'
    valcmd = re.match(last_name_entered, regex)
    if (last_name.get() == ""):
        messagebox.showerror(root, 'Brak nazwiska')
    elif not valcmd:
        messagebox.showerror(root, 'Nieprawidlowe nazwisko')
    else:
        messagebox.showinfo(root, 'Poprawne dane:' + last_name_entered)
        
last_label = tk.Label(root, text="Wprowadż nazwisko")
last_label.pack()
last_name = tk.Entry(root)
last_name.pack()
label_check = tk.Label(root, text="Wybierz opcje")
label_check.pack()
label_a = tk.Label(root, text="A")
label_a.pack()
option_a = tk.Checkbutton(root)
option_a.pack()
label_b = tk.Label(root, text="B")
label_b.pack()
option_b = tk.Checkbutton(root)
option_b.pack()
submit = tk.Button(root, command=validate, text="validuj")
submit.pack()

root.mainloop()