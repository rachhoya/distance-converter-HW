from tkinter import *
window=Tk()
window.config(background="steelblue1")
window.geometry("350x200")
window.title("Distance Converter")


def convert():
    answer=entry1.get()
    km=float(answer)*1.6
    output.config(text="distance in kilometers: "+str(km))

miles=Label(window,text="Enter miles:",font=("Arial",13))
miles.grid(row=0,column=0,pady=10,padx=10)

entry1=Entry(window,width=15,font=("Arial",13))
entry1.grid(row=0,column=1,pady=10)

convert=Button(window,text="Convert",relief="raised",command=convert)
convert.grid(row=1,column=0)

output=Label(window,font=13)
output.grid(row=2,column=1,pady=10)







window.mainloop()