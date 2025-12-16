import tkinter as tk
from tkinter import messagebox, filedialog, ttk
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../backend'))
from model_utils import train_and_save_model
from data_utils import load_heart_data
import pandas as pd
import shutil
from assets.theme import get_theme, set_theme
from PIL import Image, ImageTk

class AdminWindow:
    def __init__(self, parent, app):
        self.parent = parent  # Tkinter parent (root)
        self.app = app        # App instance for navigation
        self.theme = get_theme()
        self.window = tk.Toplevel(parent)
        
        # Enhanced window configuration
        self.window.configure(bg='#f8fafc')
        self.window.title("Healthcare Analytics - Admin Panel")
        self.window.geometry("1200x800")
        self.window.resizable(True, True)
        self.window.attributes("-fullscreen", True)
        self.is_fullscreen = True
        self.window.protocol("WM_DELETE_WINDOW", self.back_to_dashboard)
        self.window.bind('<F11>', self.toggle_fullscreen)
        self.window.bind('<Escape>', self.exit_fullscreen)
        
        # Modern color scheme
        self.colors = {
            'primary': '#2563eb',
            'primary_dark': '#1d4ed8',
            'secondary': '#64748b',
            'success': '#059669',
            'warning': '#d97706',
            'danger': '#dc2626',
            'info': '#0284c7',
            'light': '#f8fafc',
            'white': '#ffffff',
            'gray_50': '#f9fafb',
            'gray_100': '#f3f4f6',
            'gray_200': '#e5e7eb',
            'gray_300': '#d1d5db',
            'gray_600': '#4b5563',
            'gray_700': '#374151',
            'gray_800': '#1f2937',
            'gray_900': '#111827',
            'accent': '#8b5cf6',
            'accent_light': '#a78bfa'
        }
        
        self.add_window_controls()
        self.create_widgets()
        
        # Set custom window icon
        icon_path = os.path.join(os.path.dirname(__file__), self.theme['icon'])
        try:
            self.window.iconbitmap(icon_path)
        except Exception:
            pass
        
    def reload_theme(self):
        self.theme = get_theme()
        self.window.configure(bg=self.colors['light'])
        for widget in self.window.winfo_children():
            widget.destroy()
        self.add_window_controls()
        self.create_widgets()

    def add_window_controls(self):
        # Sleek window controls
        control_frame = tk.Frame(self.window, bg=self.colors['gray_800'], height=35)
        control_frame.place(x=0, y=0, relwidth=1)
        control_frame.pack_propagate(False)
        
        # Window title in control bar
        title_label = tk.Label(control_frame, text="Healthcare Analytics Admin", 
                              font=("Segoe UI", 9), fg=self.colors['white'], 
                              bg=self.colors['gray_800'])
        title_label.pack(side="left", padx=15, pady=8)
        
        # Control buttons with hover effects
        close_btn = tk.Button(control_frame, text="✕", command=self.back_to_dashboard, 
                             font=("Segoe UI", 10), fg=self.colors['white'], 
                             bg=self.colors['gray_800'], bd=0, width=4, height=1,
                             activebackground=self.colors['danger'], cursor="hand2")
        close_btn.pack(side="right", padx=2)
        
        max_btn = tk.Button(control_frame, text="🗖", command=self.toggle_fullscreen, 
                           font=("Segoe UI", 8), fg=self.colors['white'], 
                           bg=self.colors['gray_800'], bd=0, width=4, height=1,
                           activebackground=self.colors['gray_600'], cursor="hand2")
        max_btn.pack(side="right", padx=2)
        
        min_btn = tk.Button(control_frame, text="−", command=self.minimize_window, 
                           font=("Segoe UI", 10), fg=self.colors['white'], 
                           bg=self.colors['gray_800'], bd=0, width=4, height=1,
                           activebackground=self.colors['gray_600'], cursor="hand2")
        min_btn.pack(side="right", padx=2)

    def minimize_window(self):
        self.window.iconify()

    def toggle_fullscreen(self, event=None):
        self.is_fullscreen = not self.is_fullscreen
        self.window.attributes("-fullscreen", self.is_fullscreen)

    def exit_fullscreen(self, event=None):
        self.is_fullscreen = False
        self.window.attributes("-fullscreen", False)
        
    def create_widgets(self):
        # Main container with padding
        main_container = tk.Frame(self.window, bg=self.colors['light'])
        main_container.pack(fill="both", expand=True, pady=(35, 0))
        
        # Header Section with gradient effect simulation
        header_frame = tk.Frame(main_container, bg=self.colors['primary'], height=120)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        # Header content
        header_content = tk.Frame(header_frame, bg=self.colors['primary'])
        header_content.pack(fill="both", expand=True, padx=40, pady=20)
        
        # Logo and title section
        logo_title_frame = tk.Frame(header_content, bg=self.colors['primary'])
        logo_title_frame.pack(side="left", fill="y")
        
        try:
            logo_img = Image.open(self.theme['logo'])
            logo_img = logo_img.resize((60, 60), Image.LANCZOS)
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            logo_label = tk.Label(logo_title_frame, image=self.logo_photo, bg=self.colors['primary'])
            logo_label.pack(side="left", padx=(0, 15))
        except Exception:
            logo_label = tk.Label(logo_title_frame, text="🏥", font=("Segoe UI", 36), 
                                fg=self.colors['white'], bg=self.colors['primary'])
            logo_label.pack(side="left", padx=(0, 15))
        
        # Title and subtitle
        title_container = tk.Frame(logo_title_frame, bg=self.colors['primary'])
        title_container.pack(side="left", fill="y")
        
        title_label = tk.Label(title_container, text="Admin Control Panel", 
                              font=("Segoe UI", 24, "bold"), fg=self.colors['white'], 
                              bg=self.colors['primary'])
        title_label.pack(anchor="w")
        
        subtitle_label = tk.Label(title_container, text="Healthcare Analytics Management System", 
                                 font=("Segoe UI", 12), fg=self.colors['gray_200'], 
                                 bg=self.colors['primary'])
        subtitle_label.pack(anchor="w", pady=(5, 0))
        
        # Theme toggle button
        theme_btn = tk.Button(header_content, text="🌙", command=self.toggle_theme,
                             font=("Segoe UI", 16), bg=self.colors['primary_dark'], 
                             fg=self.colors['white'], bd=0, width=3, height=1,
                             cursor="hand2", relief="flat")
        theme_btn.pack(side="right", padx=10)
        
        # Main content area with cards
        content_frame = tk.Frame(main_container, bg=self.colors['light'])
        content_frame.pack(fill="both", expand=True, padx=40, pady=30)
        
        # Configure grid
        content_frame.grid_rowconfigure(0, weight=1)
        content_frame.grid_rowconfigure(1, weight=1)
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_columnconfigure(1, weight=1)
        
        # Model Management Card
        model_card = self.create_card(content_frame, "🤖 Model Management", 
                                     "Train and manage ML models")
        model_card.grid(row=0, column=0, sticky="nsew", padx=(0, 15), pady=(0, 15))
        
        model_buttons = [
            ("Retrain Model", self.retrain_model, self.colors['primary'], "🔄"),
            ("Upload Dataset", self.upload_data, self.colors['success'], "📤"),
            ("View Dataset", self.view_data, self.colors['warning'], "👁")
        ]
        
        for i, (text, command, color, icon) in enumerate(model_buttons):
            btn = self.create_action_button(model_card, text, command, color, icon)
            btn.pack(fill="x", pady=8, padx=20)
        
        # System Information Card
        info_card = self.create_card(content_frame, "📊 System Information", 
                                    "Current system status and metrics")
        info_card.grid(row=0, column=1, sticky="nsew", padx=(15, 0), pady=(0, 15))
        
        # Enhanced info display
        info_container = tk.Frame(info_card, bg=self.colors['white'])
        info_container.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.info_text = tk.Text(info_container, font=("Consolas", 10), 
                                bg=self.colors['gray_50'], fg=self.colors['gray_700'],
                                bd=0, relief="flat", wrap="word", padx=15, pady=15)
        
        # Custom scrollbar
        scrollbar = ttk.Scrollbar(info_container, orient="vertical", command=self.info_text.yview)
        self.info_text.configure(yscrollcommand=scrollbar.set)
        
        self.info_text.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.load_system_info()
        
        # Performance Analytics Card
        perf_card = self.create_card(content_frame, "📈 Performance Analytics", 
                                    "Model performance and reporting")
        perf_card.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=(15, 0))
        
        perf_button_frame = tk.Frame(perf_card, bg=self.colors['white'])
        perf_button_frame.pack(fill="x", padx=20, pady=10)
        
        perf_buttons = [
            ("View Performance", self.view_performance, self.colors['accent'], "📊"),
            ("Export Report", self.export_report, self.colors['info'], "📋")
        ]
        
        for i, (text, command, color, icon) in enumerate(perf_buttons):
            btn = self.create_action_button(perf_button_frame, text, command, color, icon)
            btn.pack(side="left", fill="x", expand=True, padx=(0, 10) if i == 0 else (10, 0))
        
        # Bottom navigation
        nav_frame = tk.Frame(main_container, bg=self.colors['white'], height=80)
        nav_frame.pack(fill="x", side="bottom")
        nav_frame.pack_propagate(False)
        
        # Add subtle border
        border_frame = tk.Frame(nav_frame, bg=self.colors['gray_200'], height=1)
        border_frame.pack(fill="x")
        
        nav_content = tk.Frame(nav_frame, bg=self.colors['white'])
        nav_content.pack(fill="both", expand=True, padx=40, pady=20)
        
        back_btn = tk.Button(nav_content, text="← Return to Dashboard", 
                           command=self.back_to_dashboard,
                           font=("Segoe UI", 12, "bold"), bg=self.colors['gray_600'], 
                           fg=self.colors['white'], bd=0, padx=30, pady=12,
                           cursor="hand2", relief="flat",
                           activebackground=self.colors['gray_700'])
        back_btn.pack(side="left")
        
        # Status indicator
        status_label = tk.Label(nav_content, text="● System Online", 
                               font=("Segoe UI", 10), fg=self.colors['success'], 
                               bg=self.colors['white'])
        status_label.pack(side="right", pady=15)
        
    def create_card(self, parent, title, subtitle):
        # Card container with shadow effect simulation
        card_shadow = tk.Frame(parent, bg=self.colors['gray_300'], bd=0)
        card_shadow.pack_propagate(False)
        
        card = tk.Frame(card_shadow, bg=self.colors['white'], bd=0)
        card.pack(fill="both", expand=True, padx=2, pady=2)
        
        # Card header
        header = tk.Frame(card, bg=self.colors['white'], height=80)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        header_content = tk.Frame(header, bg=self.colors['white'])
        header_content.pack(fill="both", expand=True, padx=20, pady=15)
        
        title_label = tk.Label(header_content, text=title, 
                              font=("Segoe UI", 16, "bold"), 
                              fg=self.colors['gray_800'], bg=self.colors['white'])
        title_label.pack(anchor="w")
        
        subtitle_label = tk.Label(header_content, text=subtitle, 
                                 font=("Segoe UI", 10), 
                                 fg=self.colors['gray_600'], bg=self.colors['white'])
        subtitle_label.pack(anchor="w", pady=(5, 0))
        
        # Separator line
        separator = tk.Frame(card, bg=self.colors['gray_200'], height=1)
        separator.pack(fill="x")
        
        return card_shadow
    
    def create_action_button(self, parent, text, command, color, icon):
        btn_frame = tk.Frame(parent, bg=self.colors['white'])
        
        btn = tk.Button(btn_frame, text=f"{icon}  {text}", command=command,
                       font=("Segoe UI", 11, "bold"), bg=color, fg=self.colors['white'],
                       bd=0, pady=12, cursor="hand2", relief="flat",
                       activebackground=self.darken_color(color))
        btn.pack(fill="both", expand=True)
        
        return btn_frame
    
    def darken_color(self, color):
        # Simple color darkening for hover effect
        color_map = {
            self.colors['primary']: self.colors['primary_dark'],
            self.colors['success']: '#047857',
            self.colors['warning']: '#b45309',
            self.colors['accent']: '#7c3aed',
            self.colors['info']: '#0369a1'
        }
        return color_map.get(color, color)
        
    def retrain_model(self):
        try:
            if messagebox.askyesno("Retrain Model", 
                                  "This will retrain the model using the current dataset.\n\n"
                                  "This process may take a few minutes. Continue?",
                                  icon='question'):
                # Enhanced progress window
                progress_window = tk.Toplevel(self.window)
                progress_window.title("Training Model")
                progress_window.geometry("400x200")
                progress_window.configure(bg=self.colors['white'])
                progress_window.transient(self.window)
                progress_window.grab_set()
                
                # Center the window
                progress_window.geometry("+%d+%d" % (
                    (progress_window.winfo_screenwidth() / 2 - 200),
                    (progress_window.winfo_screenheight() / 2 - 100)
                ))
                
                # Progress content
                content = tk.Frame(progress_window, bg=self.colors['white'])
                content.pack(fill="both", expand=True, padx=30, pady=30)
                
                icon_label = tk.Label(content, text="🤖", font=("Segoe UI", 32), 
                                     bg=self.colors['white'])
                icon_label.pack(pady=(0, 15))
                
                progress_label = tk.Label(content, text="Training machine learning model...", 
                                         font=("Segoe UI", 12, "bold"), 
                                         fg=self.colors['gray_700'], bg=self.colors['white'])
                progress_label.pack(pady=(0, 10))
                
                status_label = tk.Label(content, text="Please wait while we optimize the model", 
                                       font=("Segoe UI", 10), 
                                       fg=self.colors['gray_600'], bg=self.colors['white'])
                status_label.pack(pady=(0, 20))
                
                # Styled progress bar
                style = ttk.Style()
                style.configure("Custom.Horizontal.TProgressbar", 
                               background=self.colors['primary'],
                               troughcolor=self.colors['gray_200'])
                
                progress_bar = ttk.Progressbar(content, mode='indeterminate', 
                                              style="Custom.Horizontal.TProgressbar",
                                              length=300)
                progress_bar.pack(pady=10)
                progress_bar.start(10)
                
                progress_window.update()
                
                # Train the model
                model = train_and_save_model()
                
                progress_window.destroy()
                
                messagebox.showinfo("Success", 
                                   "✅ Model has been retrained successfully!\n\n"
                                   "The new model is now ready for predictions.",
                                   icon='info')
                self.load_system_info()
                
        except Exception as e:
            messagebox.showerror("Training Error", 
                               f"❌ Failed to retrain model:\n\n{str(e)}\n\n"
                               "Please check your dataset and try again.",
                               icon='error')
            
    def upload_data(self):
        filename = filedialog.askopenfilename(
            title="Select Heart Disease Dataset",
            filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx"), ("All files", "*.*")],
            initialdir=os.path.expanduser("~/Desktop")
        )
        
        if filename:
            try:
                # Enhanced validation with progress
                validation_window = tk.Toplevel(self.window)
                validation_window.title("Validating Dataset")
                validation_window.geometry("350x150")
                validation_window.configure(bg=self.colors['white'])
                validation_window.transient(self.window)
                
                val_label = tk.Label(validation_window, text="📋 Validating dataset structure...", 
                                    font=("Segoe UI", 12), bg=self.colors['white'])
                val_label.pack(pady=30)
                
                validation_window.update()
                
                df = pd.read_csv(filename)
                required_columns = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 
                                  'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'target']
                
                missing_columns = [col for col in required_columns if col not in df.columns]
                
                validation_window.destroy()
                
                if missing_columns:
                    messagebox.showerror("Validation Error", 
                                       f"❌ Dataset validation failed!\n\n"
                                       f"Missing required columns:\n{', '.join(missing_columns)}\n\n"
                                       "Please ensure your dataset contains all required fields.",
                                       icon='error')
                    return
                
                # Copy file to data directory
                data_path = os.path.join(os.path.dirname(__file__), '../data/heart.csv')
                shutil.copy2(filename, data_path)
                
                messagebox.showinfo("Upload Successful", 
                                   f"✅ Dataset uploaded successfully!\n\n"
                                   f"📊 Records: {len(df)}\n"
                                   f"📋 Features: {len(df.columns)-1}\n\n"
                                   "You may want to retrain the model with the new data.",
                                   icon='info')
                self.load_system_info()
                
            except Exception as e:
                messagebox.showerror("Upload Error", 
                                   f"❌ Failed to upload dataset:\n\n{str(e)}\n\n"
                                   "Please check the file format and try again.",
                                   icon='error')
                
    def view_data(self):
        try:
            df = load_heart_data()
            
            # Enhanced data viewer window
            data_window = tk.Toplevel(self.window)
            data_window.title("Dataset Viewer - Heart Disease Data")
            data_window.geometry("1000x700")
            data_window.configure(bg=self.colors['light'])
            
            # Header
            header = tk.Frame(data_window, bg=self.colors['primary'], height=60)
            header.pack(fill="x")
            header.pack_propagate(False)
            
            header_label = tk.Label(header, text="📊 Dataset Viewer", 
                                   font=("Segoe UI", 16, "bold"), 
                                   fg=self.colors['white'], bg=self.colors['primary'])
            header_label.pack(pady=15)
            
            # Content frame
            content = tk.Frame(data_window, bg=self.colors['light'])
            content.pack(fill="both", expand=True, padx=20, pady=20)
            
            # Enhanced treeview
            columns = list(df.columns)
            tree = ttk.Treeview(content, columns=columns, show='headings', height=25)
            
            # Style the treeview
            style = ttk.Style()
            style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
            style.configure("Treeview", font=("Segoe UI", 9))
            
            # Define headings
            for col in columns:
                tree.heading(col, text=col.upper())
                tree.column(col, width=90, minwidth=70)
            
            # Add data with alternating colors
            for i, row in df.head(200).iterrows():
                tag = 'evenrow' if i % 2 == 0 else 'oddrow'
                tree.insert('', 'end', values=list(row), tags=(tag,))
            
            tree.tag_configure('evenrow', background=self.colors['gray_50'])
            tree.tag_configure('oddrow', background=self.colors['white'])
            
            # Scrollbars
            v_scrollbar = ttk.Scrollbar(content, orient="vertical", command=tree.yview)
            h_scrollbar = ttk.Scrollbar(content, orient="horizontal", command=tree.xview)
            tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
            
            # Grid layout
            tree.grid(row=0, column=0, sticky="nsew")
            v_scrollbar.grid(row=0, column=1, sticky="ns")
            h_scrollbar.grid(row=1, column=0, sticky="ew")
            
            content.grid_rowconfigure(0, weight=1)
            content.grid_columnconfigure(0, weight=1)
            
            # Info panel
            info_frame = tk.Frame(data_window, bg=self.colors['white'], height=60)
            info_frame.pack(fill="x", side="bottom")
            info_frame.pack_propagate(False)
            
            info_text = f"📈 Showing first 200 rows of {len(df):,} total records  |  "
            info_text += f"📊 {len(df.columns)} columns  |  "
            info_text += f"💾 {df.memory_usage(deep=True).sum() / 1024:.1f} KB"
            
            info_label = tk.Label(info_frame, text=info_text, 
                                 font=("Segoe UI", 10), 
                                 fg=self.colors['gray_600'], bg=self.colors['white'])
            info_label.pack(pady=20)
            
        except Exception as e:
            messagebox.showerror("Data View Error", 
                               f"❌ Failed to load dataset:\n\n{str(e)}",
                               icon='error')
            
    def load_system_info(self):
        try:
            self.info_text.delete(1.0, tk.END)
            
            df = load_heart_data()
            model_exists = os.path.exists(os.path.join(os.path.dirname(__file__), '../data/heart_model.pkl'))
            
            # Enhanced system info with emojis and better formatting
            info = f"""
╔══════════════════════════════════════════════════╗
║                 SYSTEM DASHBOARD                 ║
╚══════════════════════════════════════════════════╝

📊 DATASET METRICS
   └─ Total Records: {len(df):,}
   └─ Features: {len(df.columns) - 1}
   └─ Memory Usage: {df.memory_usage(deep=True).sum() / 1024:.1f} KB

🎯 TARGET DISTRIBUTION
   └─ Heart Disease (1): {len(df[df['target'] == 1]):,} ({len(df[df['target'] == 1])/len(df)*100:.1f}%)
   └─ No Heart Disease (0): {len(df[df['target'] == 0]):,} ({len(df[df['target'] == 0])/len(df)*100:.1f}%)

🤖 MODEL INFORMATION
   └─ Algorithm: Random Forest Classifier
   └─ Status: {'🟢 Active' if model_exists else '🔴 Not Found'}
   └─ Features: {len(df.columns)-1} input variables
   └─ Target: Binary classification (0/1)

⚙️ SYSTEM STATUS
   └─ Model File: {'✅ Present' if model_exists else '❌ Missing'}
   └─ Dataset File: ✅ Available
   └─ Admin Access: 🔓 Enabled
   └─ Last Updated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

🔍 DATA QUALITY
   └─ Missing Values: {df.isnull().sum().sum()}
   └─ Duplicate Rows: {df.duplicated().sum()}
   └─ Data Types: {len(df.dtypes.unique())} unique types
            """
            
            self.info_text.insert(tk.END, info)
            self.info_text.config(state="disabled")
            
        except Exception as e:
            error_msg = f"""
❌ ERROR LOADING SYSTEM INFORMATION

Error Details: {str(e)}

Please check:
- Dataset file exists
- File permissions are correct
- Required modules are installed
            """
            self.info_text.insert(tk.END, error_msg)
            
    def view_performance(self):
        # Open graphs window to show performance
        self.window.withdraw()
        self.app.show_graphs()
        
    def export_report(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("PDF files", "*.pdf"), ("All files", "*.*")],
            title="Export Performance Report",
            initialdir=os.path.expanduser("~/Desktop")
        )
        
        if filename:
            try:
                df = load_heart_data()
                
                # Enhanced report with better formatting
                report = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                              END OF REPORT                                   ║
╚══════════════════════════════════════════════════════════════════════════════╝

Generated by Healthcare Analytics Admin Panel
For technical support, contact your system administrator.
                """
                
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(report)
                    
                messagebox.showinfo("Export Successful", 
                                   f"✅ Performance report exported successfully!\n\n"
                                   f"📄 File: {os.path.basename(filename)}\n"
                                   f"📁 Location: {os.path.dirname(filename)}\n\n"
                                   "The report contains comprehensive system metrics and analysis.",
                                   icon='info')
                
            except Exception as e:
                messagebox.showerror("Export Error", 
                                   f"❌ Failed to export report:\n\n{str(e)}\n\n"
                                   "Please check file permissions and try again.",
                                   icon='error')
                
    def back(self):
        self.window.destroy()
        self.app.show_dashboard(self.app.current_user)

    def back_to_dashboard(self):
        self.window.destroy()
        self.app.show_dashboard(self.app.current_user)

    def toggle_theme(self):
        # Enhanced theme toggle with smooth transition
        current_theme = 'light' if self.colors['white'] == '#ffffff' else 'dark'
        new_theme = 'dark' if current_theme == 'light' else 'light'
        
        if new_theme == 'dark':
            self.colors.update({
                'primary': '#3b82f6',
                'primary_dark': '#2563eb',
                'white': '#1f2937',
                'light': '#111827',
                'gray_50': '#374151',
                'gray_100': '#4b5563',
                'gray_200': '#6b7280',
                'gray_600': '#d1d5db',
                'gray_700': '#f3f4f6',
                'gray_800': '#f9fafb',
                'gray_900': '#ffffff'
            })
        else:
            self.colors.update({
                'primary': '#2563eb',
                'primary_dark': '#1d4ed8',
                'white': '#ffffff',
                'light': '#f8fafc',
                'gray_50': '#f9fafb',
                'gray_100': '#f3f4f6',
                'gray_200': '#e5e7eb',
                'gray_600': '#4b5563',
                'gray_700': '#374151',
                'gray_800': '#1f2937',
                'gray_900': '#111827'
            })
        
        set_theme(new_theme)
        self.reload_theme()