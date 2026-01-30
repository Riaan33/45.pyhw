from tkinter import *
import random

root=Tk()
root.title("color game")
root.geometry("600x600")

color_name=Label()
text_color=Label()

color_name.place(relx=0.5,rely=0.5,anchor=CENTER)
text_color.place(relx=0.6,rely=0.5,anchor=CENTER)

class game:
    def __init__(self):
        self.__score=0
    def updateGame(self):
        self.color=["red","orange","yellow","green","blue","purple","black","grey"]
        self.text=["RED","ORANGE","YELLOW","GREEN","BLUE","PURPLE","BLACK","GRAY"]
        self.random_color=random.randint(0,7)
        self.random_text=random.randint(0,7)
        color_name["fg"]=self.color[self.random_color]
        text_color["text"]=self.text[self.random_text]

object=game()

btn=Button(root,text="start",command=object.updateGame)
btn.place(relx=0.25,rely=0.75,anchor=CENTER)

root.mainloop()