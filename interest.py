from tkinter import *
window=Tk()
window.title("interest calc")
window.geometry("500x400")

label=Label(text="This is a interest calc app",fg="white",bg="blue")
label.pack()
add1=Label(text="Enter princible amount")
add1.pack()
a=Entry()
a.pack()
add2=Label(text="Enter rate of interest")
add2.pack()
a2=Entry()
a2.pack()
add3=Label(text="Enter amount of time in months")
add3.pack()
a3=Entry()
a3.pack()

def simple():
    n=int(a.get())
    m=float(a2.get())
    k=m/100
    c=int(a3.get())
    t=n*k*c
    msg=f"The simple interest is {t}"
    text.insert(END,msg)



button=Button(text="click me for simple interest",command=simple)
button.pack()
text=Text()
text.pack()
window.mainloop()