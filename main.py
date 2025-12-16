import tkinter as tk
from tkinter import messagebox
import sys
import os
import logging
import traceback

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Import theme manager
from assets.theme import _theme_manager

# Import GUI modules
from gui.welcome import WelcomeWindow
from gui.dashboard import DashboardWindow
from gui.prediction_form import PredictionFormWindow
from gui.prediction_result import PredictionResultWindow
from gui.history import HistoryWindow
from gui.graphs import GraphsWindow
from gui.admin import AdminWindow
from gui.help_about import HelpAboutWindow

# Setup logging
LOG_PATH = os.path.join(os.path.dirname(__file__), 'error.log')
logging.basicConfig(
    filename=LOG_PATH,
    filemode='a',
    format='%(asctime)s %(levelname)s: %(message)s',
    level=logging.ERROR
)

class HeartDiseaseApp:
    def __init__(self):
        try:
            self.root = tk.Tk()
            self.root.title("Heart Disease Analysis Application")
            self.root.geometry("400x300")
            self.root.resizable(True, True)
            self.root.state('zoomed')  # Start maximized
            # Center the window
            self.center_window(self.root)
            
            # Initialize theme manager
            self.theme_manager = _theme_manager
            
            # Initialize variables
            self.current_user = None
            self.welcome_window = None
            self.dashboard_window = None
            self.prediction_form_window = None
            self.prediction_result_window = None
            self.history_window = None
            self.graphs_window = None
            self.admin_window = None
            self.help_window = None
            
            # Create splash screen
            self.create_splash_screen()
        except Exception as e:
            logging.error(f"Error initializing HeartDiseaseApp: {e}", exc_info=True)
            print(f"Error initializing HeartDiseaseApp: {e}")
            messagebox.showerror("Error", f"Initialization failed: {str(e)}")
            raise
            
    def center_window(self, window):
        window.update_idletasks()
        width = window.winfo_width()
        height = window.winfo_height()
        x = (window.winfo_screenwidth() // 2) - (width // 2)
        y = (window.winfo_screenheight() // 2) - (height // 2)
        window.geometry(f'{width}x{height}+{x}+{y}')
        
    def create_splash_screen(self):
        # Configure root window
        self.root.configure(bg="#2c3e50")
        self.root.attributes('-alpha', 0.0)  # Start fully transparent
        # Title
        title_label = tk.Label(self.root, text="Heart Disease Analysis", 
                              font=("Arial", 24, "bold"), fg="white", bg="#2c3e50")
        title_label.pack(pady=(80,20))
        # Subtitle
        subtitle_label = tk.Label(self.root, text="Machine Learning Application", 
                                 font=("Arial", 14), fg="#bdc3c7", bg="#2c3e50")
        subtitle_label.pack(pady=(0,40))
        # Loading text
        loading_label = tk.Label(self.root, text="Loading...", 
                                font=("Arial", 12), fg="#ecf0f1", bg="#2c3e50")
        loading_label.pack()
        # Fade-in animation
        self.fade_in(self.root)
        # Auto-advance after 2 seconds
        self.root.after(2000, self.start_app)

    def fade_in(self, window, step=0.05):
        alpha = window.attributes('-alpha')
        if alpha < 1.0:
            alpha += step
            window.attributes('-alpha', alpha)
            window.after(30, lambda: self.fade_in(window, step))
        else:
            window.attributes('-alpha', 1.0)
        
    def start_app(self):
        # Instead of withdrawing the root, destroy splash widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        self.show_welcome()
        
    def show_welcome(self):
        # Clear any existing widgets from root
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Reset root window properties
        self.root.title("Heart Disease Analysis Application")
        self.root.configure(bg='#f8f9fa')
        self.root.deiconify()
        self.root.lift()
        self.root.focus_force()
        
        # Create new welcome window
        self.welcome_window = WelcomeWindow(self.root, self, use_root=True)
        
        # Force window to be visible and on top
        self.root.deiconify()
        self.root.lift()
        self.root.focus_force()
        self.root.state('zoomed')  # Maximize window
        
        # Force update
        self.root.update()
        
    def show_dashboard(self, username):
        self.current_user = username
        # Always reset prediction/result/history windows to None when returning to dashboard
        self.prediction_form_window = None
        self.prediction_result_window = None
        self.history_window = None
        if self.dashboard_window is None or not self.dashboard_window.window.winfo_exists():
            self.dashboard_window = DashboardWindow(self.root, self, username)
        else:
            self.dashboard_window.username = username
            # Update theme manager to ensure consistency
            if hasattr(self.dashboard_window, 'theme_manager'):
                self.dashboard_window.theme_manager = self.theme_manager
                self.dashboard_window.theme = self.theme_manager.get_theme()
            # Just show the window without reloading theme to preserve colors
            self.dashboard_window.window.deiconify()
            self.dashboard_window.window.lift()
            self.dashboard_window.window.focus_force()
            self.dashboard_window.window.state('zoomed')
            
    def show_prediction_form(self, username):
        if self.prediction_form_window is None or not self.prediction_form_window.window.winfo_exists():
            self.prediction_form_window = PredictionFormWindow(self.root, self, username)
        else:
            self.prediction_form_window.window.deiconify()
            
    def show_prediction_result(self, username, inputs):
        if self.prediction_result_window is None or not self.prediction_result_window.window.winfo_exists():
            self.prediction_result_window = PredictionResultWindow(self.root, self, username, inputs)
        else:
            self.prediction_result_window.window.deiconify()
            
    def show_history(self, username):
        if self.history_window is None or not self.history_window.window.winfo_exists():
            self.history_window = HistoryWindow(self.root, self, username)
        else:
            self.history_window.window.deiconify()
            
    def show_graphs(self):
        if self.graphs_window is None or not self.graphs_window.window.winfo_exists():
            self.graphs_window = GraphsWindow(self.root, self)
        else:
            self.graphs_window.window.deiconify()
            
    def show_admin(self):
        if self.admin_window is None or not self.admin_window.window.winfo_exists():
            self.admin_window = AdminWindow(self.root, self)
        else:
            self.admin_window.window.deiconify()
            
    def show_help(self):
        if self.help_window is None or not self.help_window.window.winfo_exists():
            self.help_window = HelpAboutWindow(self.root, self)
        else:
            self.help_window.window.deiconify()
            
    def run(self):
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            print("\nApplication terminated by user.")
        except Exception as e:
            logging.error(f"Error in mainloop: {e}", exc_info=True)
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            print(f"Error: {e}")
        finally:
            try:
                self.cleanup()
            except Exception as e:
                logging.error(f"Error during cleanup: {e}", exc_info=True)
                print(f"Error during cleanup: {e}")
            
    def cleanup(self):
        # Only attempt cleanup if root still exists
        try:
            if not self.root or not self.root.winfo_exists():
                return
        except:
            return
        # Close all windows
        windows = [
            self.welcome_window, self.dashboard_window, self.prediction_form_window,
            self.prediction_result_window, self.history_window, self.graphs_window,
            self.admin_window, self.help_window
        ]
        for window in windows:
            if window and hasattr(window, 'window'):
                try:
                    if window.window.winfo_exists():
                        window.window.destroy()
                except:
                    pass
        # Destroy root
        try:
            if self.root and self.root.winfo_exists():
                self.root.destroy()
        except:
            pass

def main():
    try:
        app = HeartDiseaseApp()
        app.run()
    except Exception as e:
        logging.error(f"Fatal error in main: {e}", exc_info=True)
        print(f"Fatal error in main: {e}")
        messagebox.showerror("Fatal Error", f"Application failed to start: {str(e)}")
        # Write full traceback to crash.log
        with open("crash.log", "a") as f:
            f.write("\n--- Crash at ---\n")
            f.write(traceback.format_exc())

if __name__ == "__main__":
    main()

