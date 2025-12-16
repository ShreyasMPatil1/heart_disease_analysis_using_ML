import tkinter as tk
from tkinter import messagebox
import json
import os

# File to store user accounts
USERS_FILE = "users.json"

def load_users():
    """Load existing users from file"""
    try:
        if os.path.exists(USERS_FILE):
            with open(USERS_FILE, 'r') as f:
                return json.load(f)
    except:
        pass
    return {"admin": "admin", "user": "user"}  # Default users

def save_users(users):
    """Save users to file"""
    try:
        with open(USERS_FILE, 'w') as f:
            json.dump(users, f, indent=2)
    except:
        messagebox.showwarning("Warning", "Could not save user data")

class SimpleWelcomeWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Heart Disease Analysis - Simple Welcome")
        self.root.geometry("800x600")
        self.root.configure(bg='white')
        
        self.create_widgets()
        
    def create_widgets(self):
        # Main title
        title = tk.Label(self.root, text="Heart Disease Analysis Application", 
                        font=('Arial', 24, 'bold'), bg='white', fg='black')
        title.pack(pady=(30, 20))
        
        # Subtitle
        subtitle = tk.Label(self.root, text="Choose your access option:", 
                           font=('Arial', 14), bg='white', fg='gray')
        subtitle.pack(pady=(0, 30))
        
        # Login section
        self.create_login_section()
        
        # Register section
        self.create_register_section()
        
        # Guest section
        self.create_guest_section()
        
    def create_login_section(self):
        # Login frame
        login_frame = tk.Frame(self.root, bg='lightblue', relief='solid', bd=2)
        login_frame.pack(fill='x', padx=50, pady=10)
        
        # Login title
        login_title = tk.Label(login_frame, text="🔑 LOGIN (Existing Users)", 
                              font=('Arial', 16, 'bold'), bg='lightblue', fg='black')
        login_title.pack(pady=10)
        
        # Login fields
        tk.Label(login_frame, text="Username:", bg='lightblue').pack()
        self.login_username = tk.Entry(login_frame, font=('Arial', 12))
        self.login_username.pack(pady=5)
        
        tk.Label(login_frame, text="Password:", bg='lightblue').pack()
        self.login_password = tk.Entry(login_frame, show="*", font=('Arial', 12))
        self.login_password.pack(pady=5)
        
        # Login button
        login_btn = tk.Button(login_frame, text="🔑 SIGN IN", command=self.login,
                             font=('Arial', 14, 'bold'), bg='blue', fg='white', height=2)
        login_btn.pack(pady=10)
        
    def create_register_section(self):
        # Register frame
        register_frame = tk.Frame(self.root, bg='lightcoral', relief='solid', bd=2)
        register_frame.pack(fill='x', padx=50, pady=10)
        
        # Register title
        register_title = tk.Label(register_frame, text="📝 REGISTER (New Users)", 
                                 font=('Arial', 16, 'bold'), bg='lightcoral', fg='black')
        register_title.pack(pady=10)
        
        # Register fields
        tk.Label(register_frame, text="New Username:", bg='lightcoral').pack()
        self.register_username = tk.Entry(register_frame, font=('Arial', 12))
        self.register_username.pack(pady=5)
        
        tk.Label(register_frame, text="New Password:", bg='lightcoral').pack()
        self.register_password = tk.Entry(register_frame, show="*", font=('Arial', 12))
        self.register_password.pack(pady=5)
        
        tk.Label(register_frame, text="Confirm Password:", bg='lightcoral').pack()
        self.register_confirm = tk.Entry(register_frame, show="*", font=('Arial', 12))
        self.register_confirm.pack(pady=5)
        
        # Register button
        register_btn = tk.Button(register_frame, text="📝 CREATE ACCOUNT", command=self.register,
                                font=('Arial', 14, 'bold'), bg='red', fg='white', height=2)
        register_btn.pack(pady=10)
        
    def create_guest_section(self):
        # Guest frame
        guest_frame = tk.Frame(self.root, bg='lightgreen', relief='solid', bd=2)
        guest_frame.pack(fill='x', padx=50, pady=10)
        
        # Guest title
        guest_title = tk.Label(guest_frame, text="👤 GUEST ACCESS", 
                              font=('Arial', 16, 'bold'), bg='lightgreen', fg='black')
        guest_title.pack(pady=10)
        
        # Guest info
        guest_info = tk.Label(guest_frame, text="Try the application without registration", 
                             bg='lightgreen', fg='black')
        guest_info.pack(pady=5)
        
        # Guest button
        guest_btn = tk.Button(guest_frame, text="👤 CONTINUE AS GUEST", command=self.guest_access,
                             font=('Arial', 14, 'bold'), bg='green', fg='white', height=2)
        guest_btn.pack(pady=10)
        
    def login(self):
        print("DEBUG: Login button clicked!")
        username = self.login_username.get().strip()
        password = self.login_password.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
        
        users = load_users()
        
        if username in users and users[username] == password:
            messagebox.showinfo("Success", f"Welcome back, {username}!")
            print(f"DEBUG: Login successful for {username}")
        else:
            messagebox.showerror("Error", "Invalid username or password!\n\nTry: admin/admin or user/user")
            
    def register(self):
        print("DEBUG: Register button clicked!")
        username = self.register_username.get().strip()
        password = self.register_password.get().strip()
        confirm_password = self.register_confirm.get().strip()
        
        print(f"DEBUG: Username: '{username}'")
        print(f"DEBUG: Password: '{password}'")
        print(f"DEBUG: Confirm: '{confirm_password}'")
        
        if not username:
            messagebox.showerror("Error", "Username cannot be empty!")
            return
        
        if not password:
            messagebox.showerror("Error", "Password cannot be empty!")
            return
        
        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match!")
            return
        
        users = load_users()
        
        if username in users:
            messagebox.showerror("Error", "Username already exists! Please choose another.")
            return
        
        # Add new user
        users[username] = password
        save_users(users)
        
        messagebox.showinfo("Success", f"✅ Registration successful! Welcome, {username}!")
        print(f"DEBUG: User '{username}' registered successfully")
        
    def guest_access(self):
        print("DEBUG: Guest access button clicked!")
        messagebox.showinfo("Guest Access", "👤 Welcome, Guest!")
        print("DEBUG: Guest access granted")
        
    def run(self):
        print("DEBUG: Simple welcome window starting")
        self.root.mainloop()

if __name__ == "__main__":
    app = SimpleWelcomeWindow()
    app.run() 