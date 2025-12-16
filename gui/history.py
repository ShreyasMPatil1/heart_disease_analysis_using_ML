import tkinter as tk
from tkinter import messagebox, filedialog
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../backend'))
from history_manager import history_manager
from assets.theme import get_theme, set_theme, _theme_manager

class HistoryWindow:
    def __init__(self, parent, app, username):
        self.parent = parent
        self.app = app
        self.username = username
        
        # Use centralized theme manager
        if hasattr(app, 'theme_manager'):
            self.theme_manager = app.theme_manager
            self.theme = self.theme_manager.get_theme()
        else:
            self.theme_manager = _theme_manager
            self.theme = self.theme_manager.get_theme()
            
        self.window = tk.Toplevel(parent)
        self.window.title("Prediction History - Medical Analytics Dashboard")
        self.window.configure(bg=self.theme['main_bg'])
        self.window.state('zoomed')
        self.window.resizable(True, True)
        self.bg_photo = None
        # Set window icon and properties
        self.window.iconbitmap() if hasattr(self.window, 'iconbitmap') else None
        self.create_enhanced_widgets()
        self.load_history()
        self.window.deiconify()
        self.window.lift()
        self.window.focus_force()

    def create_enhanced_widgets(self):
        # Enhanced color scheme
        colors = {
            'primary': '#2c3e50',      # Dark blue-gray
            'secondary': '#34495e',     # Slightly lighter blue-gray
            'accent': '#3498db',        # Bright blue
            'success': '#27ae60',       # Green
            'warning': '#f39c12',       # Orange
            'danger': '#e74c3c',        # Red
            'light': '#ecf0f1',         # Light gray
            'white': '#ffffff',
            'text_dark': '#2c3e50',
            'text_light': '#7f8c8d',
            'gradient_start': '#667eea', # Gradient colors
            'gradient_end': '#764ba2'
        }
        
        # Main container with shadow effect
        main_container = tk.Frame(self.window, bg='#f8f9fa', relief='flat')
        main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Create shadow frame
        shadow_frame = tk.Frame(main_container, bg='#d0d7de', relief='flat')
        shadow_frame.place(x=8, y=8, relwidth=1, relheight=1)
        
        # Main content frame with rounded appearance
        content_frame = tk.Frame(main_container, bg=colors['white'], relief='flat', bd=0)
        content_frame.pack(fill="both", expand=True)
        
        # Enhanced Header Section
        header_frame = tk.Frame(content_frame, bg=colors['primary'], height=120, relief='flat')
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        # Header gradient effect (simulated with overlapping frames)
        gradient_frame = tk.Frame(header_frame, bg=colors['secondary'], height=4)
        gradient_frame.pack(fill="x", side="bottom")
        
        # Logo and Title Container
        logo_title_container = tk.Frame(header_frame, bg=colors['primary'])
        logo_title_container.pack(fill="both", expand=True, padx=30, pady=20)
        
        # Enhanced Logo Section
        logo_section = tk.Frame(logo_title_container, bg=colors['primary'])
        logo_section.pack(side="left", fill="y")
        
        try:
            from PIL import Image, ImageTk, ImageFilter, ImageEnhance
            logo_path = os.path.join(os.path.dirname(__file__), 'heart_logo.jpeg')
            logo_img = Image.open(logo_path)
            # Enhanced logo processing
            logo_img = logo_img.resize((80, 80), Image.LANCZOS)
            enhancer = ImageEnhance.Brightness(logo_img)
            logo_img = enhancer.enhance(1.2)
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            
            # Logo with circular background
            logo_bg = tk.Frame(logo_section, bg=colors['accent'], width=100, height=100)
            logo_bg.pack(pady=10)
            logo_bg.pack_propagate(False)
            
            logo_label = tk.Label(logo_bg, image=self.logo_photo, bg=colors['accent'], 
                                relief='flat', bd=0)
            logo_label.place(relx=0.5, rely=0.5, anchor='center')
            
        except Exception:
            # Fallback with enhanced styling
            logo_bg = tk.Frame(logo_section, bg=colors['accent'], width=100, height=100)
            logo_bg.pack(pady=10)
            logo_bg.pack_propagate(False)
            
            logo_label = tk.Label(logo_bg, text="♥", font=("Georgia", 42, "bold"), 
                                fg=colors['white'], bg=colors['accent'], relief='flat')
            logo_label.place(relx=0.5, rely=0.5, anchor='center')
        
        # Enhanced Title Section
        title_section = tk.Frame(logo_title_container, bg=colors['primary'])
        title_section.pack(side="left", fill="both", expand=True, padx=(30, 0))
        
        # Main title
        title_label = tk.Label(title_section, text="Prediction History", 
                             font=("Georgia", 32, "bold"), 
                             fg=colors['white'], bg=colors['primary'])
        title_label.pack(anchor="w", pady=(15, 5))
        
        # Subtitle
        subtitle_label = tk.Label(title_section, text="Medical Analytics Dashboard", 
                                font=("Georgia", 14, "italic"), 
                                fg=colors['light'], bg=colors['primary'])
        subtitle_label.pack(anchor="w")
        
        # User info
        user_info = tk.Label(title_section, text=f"User: {self.username}", 
                           font=("Georgia", 12), 
                           fg=colors['light'], bg=colors['primary'])
        user_info.pack(anchor="w", pady=(10, 0))
        
        # Enhanced Main Content Area
        content_area = tk.Frame(content_frame, bg=colors['white'])
        content_area.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Background with subtle pattern
        try:
            from PIL import ImageFilter, ImageDraw
            bg_path = os.path.join(os.path.dirname(__file__), 'hosp_logo.jpg')
            self.bg_photo = None
            bg_label = tk.Label(content_area, bg=colors['white'])
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
            bg_label.lower()
            
            def resize_bg(event):
                w, h = event.width, event.height
                if w > 0 and h > 0:
                    img = Image.open(bg_path).resize((w, h), Image.LANCZOS)
                    # Enhanced blur and opacity
                    img = img.filter(ImageFilter.GaussianBlur(radius=12))
                    # Create overlay for better text readability
                    overlay = Image.new('RGBA', (w, h), (255, 255, 255, 220))
                    img = img.convert('RGBA')
                    img = Image.alpha_composite(img, overlay)
                    self.bg_photo = ImageTk.PhotoImage(img)
                    bg_label.config(image=self.bg_photo)
            
            content_area.bind('<Configure>', resize_bg)
        except Exception:
            # Fallback with gradient-like background
            bg_label = tk.Label(content_area, bg='#fafbfc')
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
            bg_label.lower()
        
        # Enhanced Table Section
        table_container = tk.Frame(content_area, bg='white')  # or use your theme color
        table_container.pack(fill="both", expand=True, padx=40, pady=30)
        
        # Table title
        table_title = tk.Label(table_container, text="Medical Prediction Records",
                       font=("Georgia", 18, "bold"),
                       fg=colors['text_dark'], bg=colors['white'])  # Use a valid color
        table_title.pack(anchor="w", pady=(0, 15))
        
        # Enhanced Table Styling - using simple listbox instead of treeview
        # No ttk styling needed for listbox
        
        # Table frame with border
        table_frame = tk.Frame(table_container, bg=colors['primary'], relief='flat', bd=2)
        table_frame.pack(fill="both", expand=True)
        
        # Scrollable table
        table_scroll_frame = tk.Frame(table_frame, bg=colors['white'])
        table_scroll_frame.pack(fill="both", expand=True, padx=2, pady=2)
        
        # Simple listbox instead of treeview to avoid ttk conflicts
        self.history_listbox = tk.Listbox(table_scroll_frame, 
                                         font=("Courier New", 11),  # Monospaced font for alignment
                                         bg=colors['white'],
                                         fg=colors['text_dark'],
                                         selectbackground=colors['accent'],
                                         selectforeground=colors['white'],
                                         height=15,
                                         relief='solid',
                                         bd=1)
        
        # Scrollbar
        v_scrollbar = tk.Scrollbar(table_scroll_frame, orient="vertical", command=self.history_listbox.yview)
        self.history_listbox.configure(yscrollcommand=v_scrollbar.set)
        
        # Pack listbox and scrollbar
        self.history_listbox.pack(side="left", fill="both", expand=True)
        v_scrollbar.pack(side="right", fill="y")
        
        # Enhanced Button Section
        button_container = tk.Frame(content_area, bg='white')  # or use colors['white'] for consistency
        button_container.pack(pady=30)
        
        # Button styling function
        def create_enhanced_button(parent, text, command, bg_color, icon=""):
            btn_frame = tk.Frame(parent, bg=bg_color, relief='flat', bd=0)
            btn_frame.pack(side="left", padx=15)
            
            btn = tk.Button(btn_frame, text=f"{icon} {text}", command=command,
                          font=("Georgia", 13, "bold"),
                          bg=bg_color, fg=colors['white'],
                          activebackground=self.darken_color(bg_color),
                          activeforeground=colors['white'],
                          relief='flat', bd=0, cursor="hand2",
                          padx=25, pady=12)
            btn.pack(padx=3, pady=3)
            
            # Hover effects
            def on_enter(e):
                btn.config(bg=self.darken_color(bg_color))
            def on_leave(e):
                btn.config(bg=bg_color)
            
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
            
            return btn
        
        # Enhanced buttons
        self.export_btn = create_enhanced_button(button_container, "Export to CSV", 
                                                self.export_csv, colors['success'], "📁")
        
        self.back_btn = create_enhanced_button(button_container, "Return to Dashboard", 
                                             self.back, colors['danger'], "🏠")
        
        # Bind double-click event
        self.history_listbox.bind("<Double-1>", self.on_double_click)
        
        # Add status bar
        self.create_status_bar(content_frame, colors)
    
    def darken_color(self, color):
        """Utility function to darken a hex color"""
        color_map = {
            '#27ae60': '#219a52',
            '#e74c3c': '#c0392b',
            '#3498db': '#2980b9'
        }
        return color_map.get(color, color)
    
    def create_status_bar(self, parent, colors):
        """Create an enhanced status bar"""
        status_frame = tk.Frame(parent, bg=colors['light'], height=40, relief='flat')
        status_frame.pack(fill="x", side="bottom")
        status_frame.pack_propagate(False)
        
        # Status text
        self.status_var = tk.StringVar()
        self.status_var.set("Ready • Medical History Dashboard")
        
        status_label = tk.Label(status_frame, textvariable=self.status_var,
                              font=("Georgia", 10), fg=colors['text_light'],
                              bg=colors['light'], anchor="w")
        status_label.pack(side="left", padx=20, pady=10)
        
        # Record count
        self.record_count_var = tk.StringVar()
        record_count_label = tk.Label(status_frame, textvariable=self.record_count_var,
                                    font=("Georgia", 10), fg=colors['text_light'],
                                    bg=colors['light'], anchor="e")
        record_count_label.pack(side="right", padx=20, pady=10)

    def load_history(self):
        # Clear existing items
        self.history_listbox.delete(0, tk.END)
        # Add header row with all feature names
        feature_names = [
            'age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal'
        ]
        header = ' '.join([f"{name:<8}" for name in feature_names]) + "  Prediction     Confidence"
        self.history_listbox.insert(tk.END, header)
        self.history_listbox.insert(tk.END, '-' * (len(header)+5))
        
        if self.username == "Guest":
            self.history_listbox.insert(tk.END, f"{'Guest':<8} {'Session':<8} {'Limited':<8} {'Access':<8} {'N/A':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'Limited Access':<15} {'N/A':<12}")
            self.record_count_var.set("Records: Guest Mode")
            self.status_var.set("Guest Mode • Limited functionality")
        else:
            history_data = history_manager.get_user_history(self.username)
            if history_data.empty:
                self.history_listbox.insert(tk.END, f"{'No':<8} {'records':<8} {'found':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'-':<8} {'Start making predictions':<15} {'':<12}")
                self.record_count_var.set("Records: 0")
                self.status_var.set("Ready • No prediction history found")
            else:
                for index, row in history_data.iterrows():
                    # row['inputs'] is a string or list; parse as list
                    inputs = row['inputs']
                    if isinstance(inputs, str):
                        # Try to parse as list
                        try:
                            import ast
                            inputs_list = ast.literal_eval(inputs)
                        except Exception:
                            inputs_list = [inputs]
                    else:
                        inputs_list = list(inputs)
                    # Pad/truncate to 13
                    inputs_list = (inputs_list + ['']*13)[:13]
                    prediction_text = "❤️" if row['prediction'] == 1 else "✅"
                    probability_text = f"{row['probability']:.1%}"
                    entry_text = ' '.join([f"{str(val):<8}" for val in inputs_list]) + f"  {prediction_text:<15} {probability_text:<12}"
                    self.history_listbox.insert(tk.END, entry_text)
                record_count = len(history_data)
                self.record_count_var.set(f"Records: {record_count}")
                self.status_var.set(f"Loaded {record_count} prediction records successfully")

    def export_csv(self):
        if self.username == "Guest":
            messagebox.showwarning("Export Limitation", 
                                 "📊 CSV export functionality is not available for guest users.\n\n"
                                 "Please create an account to access full features.")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            title="📁 Export Medical History to CSV",
            initialfile=f"{self.username}_medical_history.csv"
        )
        
        if filename:
            try:
                history_data = history_manager.get_user_history(self.username)
                history_data.to_csv(filename, index=False)
                self.status_var.set(f"✅ History exported successfully to {os.path.basename(filename)}")
                messagebox.showinfo("Export Successful", 
                                  f"📊 Medical history has been successfully exported!\n\n"
                                  f"File saved as: {os.path.basename(filename)}\n"
                                  f"Location: {os.path.dirname(filename)}")
            except Exception as e:
                self.status_var.set("❌ Export failed")
                messagebox.showerror("Export Error", 
                                   f"❌ Failed to export medical history:\n\n"
                                   f"Error: {str(e)}\n\n"
                                   f"Please try again or contact support.")

    def on_double_click(self, event):
        selection = self.history_listbox.curselection()
        if selection:
            selected_text = self.history_listbox.get(selection[0])
            # Parse the selected text to extract values
            parts = selected_text.split(" | ")
            if len(parts) >= 4:
                values = [parts[0], parts[1], parts[2], parts[3]]
                self.show_enhanced_details(values)

    def show_enhanced_details(self, values):
        """Enhanced detail view with better styling"""
        detail_window = tk.Toplevel(self.window)
        detail_window.title("📋 Detailed Prediction Analysis")
        detail_window.geometry("600x500")
        detail_window.configure(bg='#f8f9fa')
        detail_window.resizable(True, True)
        
        # Colors for detail window
        colors = {
            'primary': '#2c3e50',
            'white': '#ffffff',
            'light': '#ecf0f1',
            'text_dark': '#2c3e50',
            'accent': '#3498db'
        }
        
        # Header
        header = tk.Frame(detail_window, bg=colors['primary'], height=80)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        header_title = tk.Label(header, text="📋 Prediction Analysis Details", 
                              font=("Georgia", 18, "bold"), 
                              fg=colors['white'], bg=colors['primary'])
        header_title.pack(pady=25)
        
        # Main content with scrollbar
        main_frame = tk.Frame(detail_window, bg=colors['white'])
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Scrollable text area
        text_frame = tk.Frame(main_frame, bg=colors['white'], relief='solid', bd=1)
        text_frame.pack(fill="both", expand=True)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")
        
        text_widget = tk.Text(text_frame, wrap="word", padx=25, pady=25,
                            font=("Georgia", 12), bg=colors['white'],
                            fg=colors['text_dark'], yscrollcommand=scrollbar.set,
                            relief='flat', bd=0)
        
        # Enhanced detail content
        detail_content = f"""
🕒 TIMESTAMP INFORMATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Date & Time: {values[0]}


🏥 MEDICAL PREDICTION RESULTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Prediction Result: {values[1]}
Confidence Level: {values[2]}


📊 ANALYSIS PARAMETERS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Input Values: {values[3]}


📋 MEDICAL DISCLAIMER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
This prediction is generated by an AI model for informational purposes only. 
It should not be considered as professional medical advice, diagnosis, or treatment. 

Always consult with qualified healthcare professionals for medical decisions.
        """
        
        text_widget.insert("1.0", detail_content)
        text_widget.config(state="disabled")
        text_widget.pack(side="left", fill="both", expand=True)
        
        scrollbar.config(command=text_widget.yview)
        
        # Close button
        btn_frame = tk.Frame(detail_window, bg='#f9f9f9')
        btn_frame.pack(pady=15)
        
        close_btn = tk.Button(btn_frame, text="✖ Close Details", 
                            command=detail_window.destroy,
                            font=("Georgia", 12, "bold"),
                            bg='#e74c3c', fg='white',
                            activebackground='#c0392b',
                            relief='flat', bd=0, cursor="hand2",
                            padx=20, pady=8)
        close_btn.pack()

    def back(self):
        self.status_var.set("🏠 Returning to dashboard...")
        # Ensure dashboard uses current theme
        if hasattr(self.app, 'dashboard_window') and self.app.dashboard_window:
            if hasattr(self.app.dashboard_window, 'theme_manager'):
                self.app.dashboard_window.theme_manager = self.theme_manager
                self.app.dashboard_window.theme = self.theme_manager.get_theme()
        self.window.destroy()
        self.app.show_dashboard(self.username)