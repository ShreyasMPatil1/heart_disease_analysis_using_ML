import tkinter as tk

root = tk.Tk()
root.title('Tkinter Test')
root.geometry('300x150')

label = tk.Label(root, text='If you see this window, Tkinter is working!', font=('Arial', 12))
label.pack(pady=20)

close_btn = tk.Button(root, text='Close', command=root.destroy)
close_btn.pack(pady=10)

root.mainloop() 