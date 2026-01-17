from tkinter import *
W = Tk()
W.title("Alert Window") 
W.geometry("500x500")
def KP(event):
    print(event.char)
W.bind("<Key>",KP)
def C(event):
    print("NOS ACTIVATED,AUTO DRS ACTIVATED,HYPERSPORT AND PARTY MODE ACTIVATED NOW LET'S GOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO")
B = Button(text="CLICK ME",bg="BLACK",fg="GREEN")
B.pack()
B.bind("<Button-1>",C)
W.mainloop()