import tkinter as tk
root = tk.Tk()
root.title("Listbox with Scrollbar")
listbox = tk.Listbox(root, height=10)
for i in range(1, 21):
    listbox.insert(tk.END, "Item " + str(i))
listbox.pack(side=tk.LEFT)
scrollbar = tk.Scrollbar(root)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)
root.mainloop()
