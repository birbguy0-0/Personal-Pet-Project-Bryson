import tkinter as tk
from PIL import Image, ImageTk

window = tk.Tk()
window.geometry("600x400")
window.title("Tamagotchi")

img_store = tk.Label(window, bg="white")
img_store.pack(fill="both", expand=True)

press = False

def fed():
    global feed, press
    press = False
    print("Fed")
    feed.destroy()
    show("006MS.png")
    window.after(10000, show, "hungie.png")

def show(char):
    global press, feed
    img = Image.open(char)
    img = img.resize((300, 300))
    pic = ImageTk.PhotoImage(img)
    img_store.config(image=pic)
    img_store.image = pic
    if char == "hungie.png" and not press:
        feed = tk.Button(button, text="Feed", command=fed)
        feed.pack(side="bottom", padx=5)
        press = True
    c.destroy()

def charizard():
    show("006MS.png")
    window.after(5000, show, "hungie.png")

button = tk.Frame(window)
button.pack(pady=10)

c = tk.Button(button, text="Charizard", command=charizard)
c.pack(side="left", padx=5)

pet = tk.Frame(window)
pet.pack(pady=10)

tk.Label(window, bg="white")

window.mainloop()