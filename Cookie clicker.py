
import tkinter as tk
import random
root = tk.Tk()
root.title("Cookie Clicker")
root.geometry("300x400")

cookie_count = 0


def click_cookie():
    global cookie_count
    cookie_count += 1
    count_label.config(text=f"Cookies: {cookie_count}")

    show_emoji()
    animate_cookie()

    
def animate_cookie():
    cookie_button.config(width=160, height=160)
    root.after(100, lambda: cookie_button.config(width=150, height=150))
emojis = ["✨", "⭐", "❤️", "🔥", "👍", "🍪", "😂"]
def show_emoji():
    # Choose a random emoji
    emoji = random.choice(emojis)
 # Create a label with the emoji
    emoji_label = tk.Label(root, text=emoji, font=("Arial", 20))



cookie_img = tk.PhotoImage(file=r"C:\Users\41387888\OneDrive - New College Durham\python file\cookie\cookie_img.png.png")  

title_label = tk.Label(root, text="Cookie Clicker", font=("Arial", 20))
title_label.pack(pady=10)

cookie_button = tk.Button(root, image=cookie_img, command=click_cookie, borderwidth=0, compound="top", text="Click Me!")
cookie_button.pack(pady=10)

count_label = tk.Label(root, text="Cookies: 0", font=("Arial", 16))
count_label.pack(pady=10)

root.mainloop()
