import tkinter as tk
from tkinter import messagebox

def test_button_click():
    print("TEST: Button clicked!")
    messagebox.showinfo("Test", "Button is working!")

def create_simple_test():
    root = tk.Tk()
    root.title("Simple Button Test")
    root.geometry("600x400")
    root.configure(bg='white')
    
    # Main container
    main_frame = tk.Frame(root, bg='white')
    main_frame.pack(expand=True, fill="both", padx=20, pady=20)
    
    # Title
    title = tk.Label(main_frame, text="Button Clickability Test", 
                     font=('Arial', 20, 'bold'), bg='white', fg='black')
    title.pack(pady=(0, 30))
    
    # Test button 1 - Simple
    btn1 = tk.Button(main_frame, text="Simple Button", command=test_button_click,
                     font=('Arial', 14), bg='blue', fg='white', height=2)
    btn1.pack(pady=10)
    
    # Test button 2 - Styled like our app
    btn2 = tk.Button(main_frame, text="📝 CREATE ACCOUNT", command=test_button_click,
                     font=('Segoe UI', 16, 'bold'), bg='#e74c3c', fg='white',
                     relief='raised', bd=3, cursor='hand2', height=3)
    btn2.pack(pady=10)
    
    # Test button 3 - Large and prominent
    btn3 = tk.Button(main_frame, text="LARGE TEST BUTTON", command=test_button_click,
                     font=('Arial', 18, 'bold'), bg='red', fg='white', height=4)
    btn3.pack(pady=10)
    
    # Instructions
    instructions = tk.Label(main_frame, text="Try clicking each button above.\nCheck console for debug output.",
                           font=('Arial', 12), bg='white', fg='gray')
    instructions.pack(pady=20)
    
    print("TEST: Simple GUI test created")
    print("TEST: Try clicking the buttons")
    
    root.mainloop()

if __name__ == "__main__":
    create_simple_test() 