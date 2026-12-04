import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        root.title("قائمة المهام")
        root.geometry("350x400")

        self.entry = tk.Entry(root, font=("Arial", 12))
        self.entry.pack(fill="x", padx=10, pady=10)
        self.entry.bind("<Return>", lambda e: self.add())

        tk.Button(root, text="إضافة", command=self.add).pack()

        self.listbox = tk.Listbox(root, font=("Arial", 12))
        self.listbox.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Button(root, text="حذف المحدد", command=self.delete).pack(pady=(0, 10))

    def add(self):
        task = self.entry.get().strip()
        if task:
            self.listbox.insert(tk.END, task)
            self.entry.delete(0, tk.END)

    def delete(self):
        sel = self.listbox.curselection()
        if sel:
            self.listbox.delete(sel[0])
        else:
            messagebox.showwarning("تنبيه", "اختر مهمة أولاً")

root = tk.Tk()
TodoApp(root)
root.mainloop()