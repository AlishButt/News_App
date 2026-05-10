from tkinter import *

FIRST_NUMBER = 0
OPERATOR = "" 
SECOND_NUMBER = 0

def get_digit(digit):
  current = result_label.cget("text")
  new = current + str(digit)
  result_label.config(text=new)

def clear():
  result_label.config(text=" ")

def get_operator(operator):
  global FIRST_NUMBER, OPERATOR
  FIRST_NUMBER = int(result_label.cget("text"))
  OPERATOR = operator
  result_label.config(text=" ")

def calculate():
  global FIRST_NUMBER, OPERATOR, SECOND_NUMBER
  SECOND_NUMBER = int(result_label.cget("text"))
  if OPERATOR == "+":
    result = FIRST_NUMBER + SECOND_NUMBER
  elif OPERATOR == "-":
    result = FIRST_NUMBER - SECOND_NUMBER
  elif OPERATOR == "*":
    result = FIRST_NUMBER * SECOND_NUMBER
  elif OPERATOR == "/":
    if SECOND_NUMBER == 0:
      result_label.config(text="Error")
      return
    result = (round(FIRST_NUMBER / SECOND_NUMBER , 2)) 
  result_label.config(text=str(result))

root = Tk()
root.title("Calculator")
root.geometry("280x380")
root.resizable(0, 0)
root.configure(bg="black")

result_label = Label(root, text=" ", bg="black", fg="white", font=("verdana", 30 , "bold"))
result_label.grid(row=0, column=0,columnspan=5,sticky= 'w' , pady=(50, 25))

btn_7 = Button(root, text="7", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_digit(7))
btn_7.grid(row=1, column=0)
btn_8 = Button(root, text="8", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_digit(8))
btn_8.grid(row=1, column=1)
btn_9 = Button(root, text="9", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_digit(9))
btn_9.grid(row=1, column=2)
btn_add = Button(root, text="+", bg="white", fg="black", font=("verdana", 14), width=5, height=2, command=lambda: get_operator("+"))
btn_add.grid(row=1, column=3)


btn_4 = Button(root, text="4", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_digit(4))
btn_4.grid(row=2, column=0)
btn_5= Button(root, text="5", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_digit(5))
btn_5.grid(row=2, column=1)
btn_6 = Button(root, text="6", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_digit(6))
btn_6.grid(row=2, column=2)
btn_sub = Button(root, text="-", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_operator("-"))
btn_sub.grid(row=2, column=3)

btn_1 = Button(root, text="1", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_digit(1))
btn_1.grid(row=3, column=0)
btn_2= Button(root, text="2", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_digit(2))
btn_2.grid(row=3, column=1)
btn_3 = Button(root, text="3", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_digit(3))
btn_3.grid(row=3, column=2)
btn_mul = Button(root, text="*", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_operator("*"))
btn_mul.grid(row=3, column=3)

btn_clr = Button(root, text="C", bg="white", fg="black", font=("verdana", 14), width=5, height=2, command=clear)
btn_clr.grid(row=4, column=0)
btn_0 = Button(root, text="0", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_digit(0))
btn_0.grid(row=4, column=1)
btn_eq = Button(root, text="=", bg="white", fg="black", font=("verdana", 14), width=5, height=2, command=calculate)
btn_eq.grid(row=4, column=2)
btn_div = Button(root, text="/", bg="white", fg="black", font=("verdana", 14), width=5, height=2 , command=lambda: get_operator("/"))
btn_div.grid(row=4, column=3)


root.mainloop()