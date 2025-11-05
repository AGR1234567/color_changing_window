from tkinter import*
from tkinter.filedialog import*

window=Tk()

list1 = ['red', 'blue', 'green', 'yellow']

def change_color():
    window.config(background=i)

def add():
    l1.insert(END, e1.get())
    e1.delete(0, END)

def delete():
    a=l1.curselection()
    if a:
        l1.delete(a)

e1=Entry(window, width = 20).pack(pady=5)
s1=Scrollbar(window, orient='vertical')
l1=Listbox(window, width=70, yscrollcommand=s1.set).pack(side=BOTTOM)
b2=Button(window, text='Add', width=10).pack(side=LEFT, padx=5, pady=5)
b3=Button(window, text='Delete', width=10).pack(side=LEFT, padx=5, pady=5)
for i in list1:
    l1.insert(END, i)


window.mainloop()