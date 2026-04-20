import tkinter as tk
from tkinter import ttk,messagebox

def show():
    messagebox.showinfo(c.get())

def btn_clicked(number):
    current=c.get()
    c.delete(0,tk.END)
    c.insert(0,str(current)+str(number))

root=tk.Tk()
root.title('calculator')
root.geometry('300x300+100+100')
root.resizable(False,False)

c=ttk.Entry(root)
c.place(x=10,y=10)
c.bind("<Return>",lambda event:show())

btn1=ttk.Button(root,text='1',command=lambda:btn_clicked(1)).place(x=10,y=50)
btn2=ttk.Button(root,text='2',command=lambda:btn_clicked(2)).place(x=110,y=50)
btn3=ttk.Button(root,text='3',command=lambda:btn_clicked(3)).place(x=210,y=50)
btn4=ttk.Button(root,text='4',command=lambda:btn_clicked(4)).place(x=10,y=100)
btn5=ttk.Button(root,text='5',command=lambda:btn_clicked(5)).place(x=110,y=100)
btn6=ttk.Button(root,text='6',command=lambda:btn_clicked(6)).place(x=210,y=100)
btn7=ttk.Button(root,text='7',command=lambda:btn_clicked(7)).place(x=10,y=150)
btn8=ttk.Button(root,text='8',command=lambda:btn_clicked(8)).place(x=110,y=150)
btn9=ttk.Button(root,text='9',command=lambda:btn_clicked(9)).place(x=210,y=150)
btn0=ttk.Button(root,text='0',command=lambda:btn_clicked(0)).place(x=110,y=200)

root.mainloop()