from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox

def handle_login():
    email = email_entry.get()
    password = password_entry.get()
    
    if email == "buttalish661@gmail.com" and password == "1234":
        messagebox.showinfo("Success" , "Login Successful")
    else:
        messagebox.showerror("Error" , "Invalid email or password")


root = Tk()

root.title("Login")
root.iconbitmap('favicon.ico')
root.geometry("400x500")
root.configure(bg="#FF07DA")

img = Image.open(r'C:\Users\adnan\OneDrive\Desktop\Python Project\flip.jpg')
resized_img = img.resize((70,70))

img = ImageTk.PhotoImage(resized_img)

img_label = Label(root , image = img)
img_label.pack(pady=20, padx=20)

Text_label = Label(root , text = "Welcome to DemonSlayer" , font = ("Arial", 20, "bold") , bg="#FF07DA" , fg="white")
Text_label.pack(pady=10)

email_label = Label(root , text = "Email" , font = ("Arial", 12) , bg="#FF07DA" , fg="white")
email_label.pack(pady=(10 , 5))

email_entry = Entry(root , width = 50)
email_entry.pack(ipady=5 , pady=(1 , 15))

password_label = Label(root , text = "Password" , font = ("Arial", 12) , bg="#FF07DA" , fg="white")
password_label.pack(pady=(10 , 5))

password_entry = Entry(root , width = 50)
password_entry.pack(ipady=5 , pady=(1 , 15))

login_button = Button(root , text = "Login" , font = ("Arial", 13) ,width=15 ,height=2 ,command=handle_login , bg="#FFFFFF" , fg="black")
login_button.pack(pady=10)


root.mainloop()