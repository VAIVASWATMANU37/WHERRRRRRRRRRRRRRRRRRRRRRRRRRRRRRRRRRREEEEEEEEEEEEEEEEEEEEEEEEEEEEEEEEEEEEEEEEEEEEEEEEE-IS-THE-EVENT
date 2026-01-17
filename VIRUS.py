from tkinter import *
from tkinter import messagebox
W = Tk()
W.title("Alert Window") 
W.geometry("500x500")
def MB():
    messagebox.showwarning("SORRY!!!","FERRARI LOST AGAIN BCZ OF THEIR STUPIDITY, NEXT YEAR WILL BE OURS! FORZA FERRARI!!!!!!!!!!!!")
B = Button(W,text="CLICK ME",bg="BLACK",fg="GREEN", command=MB)
B.place(x=0,y=0)
W.mainloop()