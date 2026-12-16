import tkinter as tk
from PIL import Image, ImageTk

window = tk.Tk()
window.geometry("600x400")
window.title("Tamagotchi")

img_store = tk.Label(window, bg="white")
img_store.pack(fill="both", expand=True)

def show(char):
    img = Image.open(char)
    img = img.resize((300, 300))
    pic = ImageTk.PhotoImage(img)
    img_store.config(image=pic)
    img_store.image = pic

def charizard():
    show("006MS.png")
    window.after(3000, show, "hungie.png")


button = tk.Frame(window)
button.pack(pady=10)

tk.Button(button, text="Charizard", command=charizard).pack(side="left", padx=5)
tk.Button(button, text="Feed", command=charizard).pack(side="bottom", padx=5)

pet = tk.Frame(window)
pet.pack(pady=10)

tk.Label(window, bg="white")

window.mainloop()