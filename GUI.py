from tkinter import *
root = Tk()
root.title("Enigma")

# Create input label
l = Label(root, text = "Input")
l.config(font =("Courier", 10))
l.grid(row=0, column=0, columnspan=3 , padx=9 , pady=1, sticky="w",)
# Create  input text widget and specify size.
input_text = Text(root, height = 10, width = 100)
input_text.grid(row=1, column=0, columnspan=3 , padx=10 , pady=5  )

# Create output label
l = Label(root, text = "output")
l.config(font =("Courier", 10))
l.grid(row=3, column=0, columnspan=1 , padx=9 , pady=1, sticky="w",)
# Create  input text widget and specify size.
output_text = Text(root, height = 10, width = 100)
output_text.grid(row=4, column=0, columnspan=3 , padx=10 , pady=5  )

def bottun_click():
    d =input_text.get("0.0", "end-1c")
    output_text.insert("0.0",d)
bottun= Button (root , text ="Code/Decode" , padx=40 ,pady= 20, command= bottun_click)
bottun.grid (row=5,column=1)

root.mainloop()