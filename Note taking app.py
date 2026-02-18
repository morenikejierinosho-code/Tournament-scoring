import tkinter as tk

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simple Notes App")
        self.geometry("400x400")

        self.notes = []  
       
        self.home = Home(self)
        self.new = NewNote(self)
        self.browse = Browse(self)
        self.categories = Categories(self)

        self.show(self.home)

    def show(self, frame):
        frame.tkraise()

class Home(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.place(relwidth=1, relheight=1)

        tk.Label(self, text="Home", font=("Arial", 20)).pack(pady=20)

        tk.Button(self, text="New Note", command=lambda: master.show(master.new)).pack(pady=10)
        tk.Button(self, text="Browse Notes", command=lambda: master.show(master.browse)).pack(pady=10)
        tk.Button(self, text="Categories", command=lambda: master.show(master.categories)).pack(pady=10)

class NewNote(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.place(relwidth=1, relheight=1)

        tk.Label(self, text="New Note", font=("Arial", 18)).pack(pady=10)

        tk.Label(self, text="Title:").pack()
        self.title_entry = tk.Entry(self)
        self.title_entry.pack()

        tk.Label(self, text="Content:").pack()
        self.text = tk.Text(self, height=8)
        self.text.pack()

        tk.Label(self, text="Category:").pack()
        self.cat = tk.StringVar(value="School")
        for c in ["School", "Work", "Personal"]:
            tk.Radiobutton(self, text=c, variable=self.cat, value=c).pack()

        tk.Label(self, text="Tags:").pack()
        self.tag1 = tk.BooleanVar()
        self.tag2 = tk.BooleanVar()
        self.tag3 = tk.BooleanVar()
        tk.Checkbutton(self, text="Important", variable=self.tag1).pack()
        tk.Checkbutton(self, text="Todo", variable=self.tag2).pack()
        tk.Checkbutton(self, text="Ideas", variable=self.tag3).pack()

        tk.Button(self, text="Save",
                  command=self.save_note).pack(pady=10)
        
        tk.Button(self, text="Back",
                  command=lambda: master.show(master.home)).pack()

        self.master = master

    def save_note(self):
        title = self.title_entry.get()
        if title:
            self.master.notes.append(title)
            self.master.browse.update_list()
            self.title_entry.delete(0, tk.END)
            self.text.delete("1.0", tk.END)

class Browse(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.place(relwidth=1, relheight=1)

        tk.Label(self, text="Saved Notes", font=("Arial", 18)).pack(pady=10)

        self.listbox = tk.Listbox(self)
        self.listbox.pack(fill="both", expand=True)

        tk.Button(self, text="Back",
                  command=lambda: master.show(master.home)).pack(pady=10)

    def update_list(self):
        self.listbox.delete(0, tk.END)
        for note in self.master.notes:
            self.listbox.insert(tk.END, note)

class Categories(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.place(relwidth=1, relheight=1)

        tk.Label(self, text="Categories", font=("Arial", 18)).pack(pady=10)

        tk.Text(self, height=12, width=40).pack()

        tk.Button(self, text="Back",
                  command=lambda: master.show(master.home)).pack(pady=10)

if __name__ == "__main__":
    app = App()
    app.mainloop()