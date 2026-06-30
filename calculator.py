

from tkinter import *

root = Tk()
root.title("My Calculator")
root.geometry("350x500")
root.configure(bg="#DFF6FF")   # พื้นหลังสีฟ้าอ่อน

# ช่องแสดงผล
display = Entry(root,
                font=("Arial", 24),
                bd=0,
                bg="#B8E8FC",   # ฟ้าอ่อน
                fg="#003049",   # ตัวหนังสือกรมท่า
                justify="right")
display.grid(row=0, column=0, columnspan=4,
             padx=10, pady=20, ipady=15, sticky="nsew")

def press(num):
    display.insert(END, num)

def clear():
    display.delete(0, END)

def equal():
    try:
        result = eval(display.get())
        display.delete(0, END)
        display.insert(END, result)
    except:
        display.delete(0, END)
        display.insert(END, "Error")

buttons = [
    ('7',1,0),('8',1,1),('9',1,2),('/',1,3),
    ('4',2,0),('5',2,1),('6',2,2),('*',2,3),
    ('1',3,0),('2',3,1),('3',3,2),('-',3,3),
    ('C',4,0),('0',4,1),('=',4,2),('+',4,3)
]

for (text,row,col) in buttons:
    if text == "C":
        color = "#FF6B6B"      # แดง
        cmd = clear
    elif text == "=":
        color = "#4D96FF"      # ฟ้าเข้ม
        cmd = equal
    elif text in ['+','-','*','/']:
        color = "#6BCBFF"      # ฟ้าสด
        cmd = lambda t=text: press(t)
    else:
        color = "#A0E7FF"      # ฟ้าอ่อน
        cmd = lambda t=text: press(t)

    Button(root,
           text=text,
           font=("Arial",18,"bold"),
           bg=color,
           fg="black",
           width=5,
           height=2,
           relief="raised",
           command=cmd).grid(row=row,column=col,
                             padx=5,pady=5,sticky="nsew")

for i in range(5):
    root.grid_rowconfigure(i, weight=1)

for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()