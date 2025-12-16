import tkinter as tk
from tkinter import messagebox
import sys
import os

print("Starting Heart Disease Analysis Application...")
print(f"Current directory: {os.getcwd()}")
print(f"Python version: {sys.version}")

try:
    # Test basic tkinter
    root = tk.Tk()
    root.withdraw()  # Hide the window
    
    # Test imports
    print("Testing imports...")
    
    # Add backend to path
    sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))
    print("Backend path added")
    
    # Test backend imports
    try:
        from backend.predictor import predictor
        print("✓ Predictor imported successfully")
    except Exception as e:
        print(f"✗ Predictor import failed: {e}")
    
    try:
        from backend.user_auth import user_auth
        print("✓ User auth imported successfully")
    except Exception as e:
        print(f"✗ User auth import failed: {e}")
    
    try:
        from backend.history_manager import history_manager
        print("✓ History manager imported successfully")
    except Exception as e:
        print(f"✗ History manager import failed: {e}")
    
    # Test GUI imports
    try:
        from gui.welcome import WelcomeWindow
        print("✓ Welcome window imported successfully")
    except Exception as e:
        print(f"✗ Welcome window import failed: {e}")
    
    try:
        from gui.dashboard import DashboardWindow
        print("✓ Dashboard window imported successfully")
    except Exception as e:
        print(f"✗ Dashboard window import failed: {e}")
    
    print("\nAll imports tested. Creating main application...")
    
    # Create a simple test window
    test_window = tk.Toplevel(root)
    test_window.title("Test - Heart Disease Analysis")
    test_window.geometry("400x300")
    
    label = tk.Label(test_window, text="Application is working!\nClick OK to start the full application.", 
                    font=("Arial", 14))
    label.pack(pady=50)
    
    def start_full_app():
        test_window.destroy()
        # root.destroy()  # Removed this line to avoid destroying the main Tkinter root
        # Import and start the main application
        from main import HeartDiseaseApp
        app = HeartDiseaseApp()
        app.run()
    
    ok_button = tk.Button(test_window, text="OK", command=start_full_app, 
                         font=("Arial", 12), bg="#3498db", fg="white")
    ok_button.pack(pady=20)
    
    root.mainloop()
    
except Exception as e:
    print(f"Error: {e}")
    messagebox.showerror("Error", f"Application failed to start: {str(e)}") 