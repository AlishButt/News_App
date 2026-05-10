from tkinter import *
from PIL import  ImageTk , Image
import os

def next_image():
  global counter
  counter += 1
  if counter >= len(images):
    counter = 0
  img_label.config(image=images[counter])




counter = 0
root = Tk()
root.title("Wallpaper Demo")
root.geometry("350x400")
root.configure(bg="black")

files = os.listdir("wallpapers")
images = []
for file in files:
  img = Image.open(os.path.join("wallpapers", file))
  img = img.resize((200, 300))
  images.append(ImageTk.PhotoImage(img))

img_label = Label(root, image=images[0])
img_label.pack(pady=(20,10))

next_button = Button(root, text="Next",bg="white", fg="black", command=next_image)
next_button.pack(pady=10)




root.mainloop()