import tkinter as tk
from tkinter import messagebox

def test_display():
    # Create a simple test window
    root = tk.Tk()
    root.title("Simple Button Test")
    root.geometry("800x600")
    root.configure(bg='white')
    
    # Force window to be visible
    root.deiconify()
    root.lift()
    root.focus_force()
    
    print("Window created")
    
    # Add a simple label at the top
    label = tk.Label(root, text="CAN YOU SEE THIS TEXT?", 
                    font=('Arial', 24, 'bold'), bg='white', fg='black')
    label.place(x=50, y=50)
    print("Label placed at (50, 50)")
    
    # Add buttons using absolute positioning
    print("Creating button 1...")
    btn1 = tk.Button(root, text="BUTTON 1", bg='red', fg='white', font=('Arial', 16))
    btn1.place(x=50, y=150)
    print("Button 1 placed at (50, 150)")
    
    print("Creating button 2...")
    btn2 = tk.Button(root, text="BUTTON 2", bg='blue', fg='white', font=('Arial', 16))
    btn2.place(x=50, y=250)
    print("Button 2 placed at (50, 250)")
    
    print("Creating button 3...")
    btn3 = tk.Button(root, text="BUTTON 3", bg='green', fg='white', font=('Arial', 16))
    btn3.place(x=50, y=350)
    print("Button 3 placed at (50, 350)")
    
    print("Creating message button...")
    msg_btn = tk.Button(root, text="MESSAGE", bg='orange', fg='black', font=('Arial', 16),
                       command=lambda: messagebox.showinfo("Test", "Button works!"))
    msg_btn.place(x=50, y=450)
    print("Message button placed at (50, 450)")
    
    # Add a colored rectangle to test if colored elements work
    print("Creating colored rectangle...")
    rect = tk.Frame(root, bg='yellow', width=200, height=50)
    rect.place(x=300, y=150)
    print("Yellow rectangle placed at (300, 150)")
    
    # Add text inside the rectangle
    rect_text = tk.Label(rect, text="YELLOW RECTANGLE", bg='yellow', fg='black')
    rect_text.place(relx=0.5, rely=0.5, anchor='center')
    
    print("All elements placed. Can you see any buttons or the yellow rectangle?")
    
    root.mainloop()

if __name__ == "__main__":
    test_display() 