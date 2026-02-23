import tkinter as tk

def respond():
    txt=entry.get()
    chat.insert(tk.END, "You: " + txt + "\nbot I: Hello! How can I help you?\n")
 
root=tk.Tk()
chat=tk.Text(root,width=50,height=20)
chat.pack()
entry=tk.Entry(root)    
tk.Button(root,text="Send",command=respond).pack()
root.mainloop()
