from tkinter import *
root = Tk()
root.geometry("600x600")
root.configure(bg="grey")

def get_Farenheit():
    Celsius = int(celsius.get())
    Farenheit_answer = (Celsius * 1.8) + 32
    farenheit.config(text="the temperature in Farenheit is " + str(Farenheit_answer))

label1 = Label(root,text="Degrees Celsius to Farenheit converter",font=("Ariel",25))
label1.place(x=20,y=50)
label2 = Label(root,text="Please enter the Degrees Celsius")
label2.place(x=25,y=200)
label3 = Label(root,text="The fareneit is...")
label3.place(x=25,y=250)

celsius = Entry(root,width=30)
celsius.place(x=250,y=200)
farenheit = Label(root)
farenheit.place(x=150,y=250)

button1 = Button(root,text="Convert",command=get_Farenheit)
button1.place(x=275,y=300)

root.mainloop()










