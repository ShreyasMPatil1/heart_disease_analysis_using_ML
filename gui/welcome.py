import tkinter as tk
from tkinter import messagebox
import sys
import os
import json
sys.path.append(os.path.join(os.path.dirname(__file__), '../backend'))
from user_auth import user_auth
import tkinter as tk
from tkinter import messagebox
import os
from assets.theme import get_theme, set_theme, _theme_manager
from PIL import Image, ImageTk
import tkinter.font as tkFont
import csv

# Centralized user file location
USERS_FILE = os.path.join(os.path.dirname(__file__), "users.json")
USERS_CSV_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "users.csv")

class WelcomeWindow:
    def __init__(self, parent, app, use_root=False):
        self.parent = parent  # Tkinter parent (root)
        self.app = app        # App instance for navigation
        self.use_root = use_root
        
        # Initialize user data by merging CSV and JSON
        self.initialize_user_data()
        
        # Initialize theme manager
        if hasattr(app, 'theme_manager'):
            self.theme_manager = app.theme_manager
        else:
            self.theme_manager = _theme_manager
        self.theme = self.theme_manager.get_theme()
        
        if use_root:
            self.window = parent
        else:
            self.window = tk.Toplevel(parent)
            self.window.title("Welcome - Heart Disease Analysis")
            self.window.geometry("1200x800")
            self.window.configure(bg=self.theme['main_bg'])
            self.window.state('zoomed')
            self.window.resizable(True, True)
        
        # Setup fonts and theme
        self.setup_fonts()
        
        # Create widgets
        self.create_widgets()
        
        # Add window controls if not using root
        if not use_root:
            self.add_window_controls()
    
    def initialize_user_data(self):
        """Initialize user data by merging CSV and JSON files"""
        try:
            # Load existing JSON users
            json_users = {}
            if os.path.exists(USERS_FILE):
                with open(USERS_FILE, 'r') as f:
                    json_users = json.load(f)
            
            # Load CSV users and merge
            csv_users = {}
            if os.path.exists(USERS_CSV_FILE):
                with open(USERS_CSV_FILE, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        username = row.get('username', '').strip()
                        password = row.get('password', '').strip()
                        if username and password:
                            csv_users[username] = password
            
            # Merge users (JSON takes precedence for conflicts)
            merged_users = {**csv_users, **json_users}
            
            # Save merged data to JSON
            with open(USERS_FILE, 'w') as f:
                json.dump(merged_users, f, indent=2)
            
            print(f"✅ User data merged successfully! Total users: {len(merged_users)}")
            
        except Exception as e:
            print(f"⚠️ Warning: Could not merge user data: {e}")
            # Fallback to default users
            default_users = {"admin": "admin", "user": "user"}
            try:
                with open(USERS_FILE, 'w') as f:
                    json.dump(default_users, f, indent=2)
            except:
                pass
    
    def setup_fonts(self):
        """Setup elegant fonts for the application"""
        self.title_font = tkFont.Font(family="Georgia", size=42, weight="bold")
        self.subtitle_font = tkFont.Font(family="Georgia", size=18, weight="normal")
        self.label_font = tkFont.Font(family="Segoe UI", size=14, weight="bold")
        self.entry_font = tkFont.Font(family="Segoe UI", size=16)
        self.button_font = tkFont.Font(family="Segoe UI", size=14, weight="bold")
        self.small_font = tkFont.Font(family="Segoe UI", size=12)
        self.large_button_font = tkFont.Font(family="Segoe UI", size=16, weight="bold")
        
    def reload_theme(self):
        self.theme = self.theme_manager.get_theme()
        self.window.configure(bg=self.theme['main_bg'])
        for widget in self.window.winfo_children():
            widget.destroy()
        if not self.use_root:
            self.add_window_controls()
        self.setup_fonts()
        self.create_widgets()

    def add_window_controls(self):
        control_frame = tk.Frame(self.window, bg=self.theme['header_bg'], height=40)
        control_frame.place(x=0, y=0, relwidth=1)
        control_frame.pack_propagate(False)
        
        # Window control buttons with elegant styling
        btn_style = {
            'font': ('Segoe UI', 10, 'bold'),
            'bg': self.theme['header_bg'],
            'fg': self.theme['text_fg'],
            'bd': 0,
            'relief': 'flat',
            'cursor': 'hand2',
            'width': 4,
            'height': 1
        }
        
        close_btn = tk.Button(control_frame, text="✕", command=self.window.destroy, **btn_style)
        close_btn.configure(activebackground='#e74c3c', activeforeground='white')
        close_btn.pack(side="right", padx=5, pady=5)
        
        max_btn = tk.Button(control_frame, text="🗖", command=self.toggle_fullscreen, **btn_style)
        max_btn.pack(side="right", padx=2, pady=5)
        
        min_btn = tk.Button(control_frame, text="−", command=self.minimize_window, **btn_style)
        min_btn.pack(side="right", padx=2, pady=5)
        
        self.window.bind('<Double-Button-1>', lambda e: self.toggle_fullscreen())

    def minimize_window(self):
        self.window.iconify()

    def toggle_fullscreen(self, event=None):
        self.is_fullscreen = not self.is_fullscreen
        self.window.attributes("-fullscreen", self.is_fullscreen)

    def exit_fullscreen(self, event=None):
        self.is_fullscreen = False
        self.window.attributes("-fullscreen", False)

    def create_widgets(self):
        theme = self.theme
        
        # Create main container with elegant styling
        main_container = tk.Frame(self.window, bg=theme['main_bg'])
        main_container.pack(fill="both", expand=True)
        
        # Left panel for branding and welcome text
        left_panel = tk.Frame(main_container, bg='#2c3e50', width=500)
        left_panel.pack(side="left", fill="y")
        left_panel.pack_propagate(False)
        
        # Right panel for access options
        right_panel = tk.Frame(main_container, bg='#ecf0f1')
        right_panel.pack(side="right", fill="both", expand=True)
        
        # Left panel content
        self.create_left_panel(left_panel)
        
        # Right panel content - SIMPLIFIED VERSION
        self.create_simple_access_panel(right_panel)
        
    def create_left_panel(self, parent):
        """Create the elegant left branding panel"""
        # Logo and branding section with premium background
        brand_frame = tk.Frame(parent, bg='#f8f9fa')
        brand_frame.pack(expand=True, fill="both", padx=40, pady=80)
        
        # Premium decorative border
        border_frame = tk.Frame(brand_frame, bg='#6c757d', height=2)
        border_frame.pack(fill='x', pady=(0, 30))
        
        # Logo with premium styling
        try:
            logo_path = os.path.join(os.path.dirname(__file__), 'heart_logo.jpeg')
            logo_img = Image.open(logo_path)
            logo_img = logo_img.resize((120, 120), Image.LANCZOS)
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            logo_label = tk.Label(brand_frame, image=self.logo_photo, bg='#f8f9fa')
            logo_label.pack(pady=(0, 30))
        except Exception as e:
            logo_label = tk.Label(brand_frame, text="♥", font=("Georgia", 80, "bold"), 
                                 fg='#dc3545', bg='#f8f9fa')
            logo_label.pack(pady=(0, 30))
        
        # Main title with premium typography
        title_label = tk.Label(brand_frame, text="Heart Disease\nAnalysis System", 
                              font=("Georgia", 32, "bold"), fg='#495057', bg='#f8f9fa',
                              justify='center')
        title_label.pack(pady=(0, 20))
        
        # Premium subtitle
        subtitle_label = tk.Label(brand_frame, 
                                 text="Advanced Machine Learning Platform\nfor Cardiovascular Risk Assessment", 
                                 font=("Georgia", 14), fg='#6c757d', bg='#f8f9fa',
                                 justify='center')
        subtitle_label.pack(pady=(0, 40))
        
        # Premium decorative line
        line_frame = tk.Frame(brand_frame, bg='#007bff', height=2, width=200)
        line_frame.pack(pady=(0, 40))
        
        # Premium features list
        features_frame = tk.Frame(brand_frame, bg='#f8f9fa')
        features_frame.pack(pady=(0, 40))
        
        features = [
            "🔬 AI-Powered Predictions",
            "📊 Comprehensive Analytics", 
            "📋 Historical Tracking",
            "🛡️ Secure & Private"
        ]
        
        for feature in features:
            feature_label = tk.Label(features_frame, text=feature, 
                                   font=("Georgia", 12, "bold"), fg='#495057', bg='#f8f9fa',
                                   anchor='w')
            feature_label.pack(fill='x', pady=8)
        
        # Premium decorative border at bottom
        border_frame2 = tk.Frame(brand_frame, bg='#6c757d', height=2)
        border_frame2.pack(fill='x', pady=(30, 0))
    
    def create_simple_access_panel(self, parent):
        """Create a premium AI-assisted access panel with elegant background"""
        # Main container with premium gradient background
        access_container = tk.Frame(parent, bg='#f8fafc')
        access_container.pack(expand=True, fill="both", padx=30, pady=30)
        
        # Create elegant background pattern with multiple gradient layers
        bg_frame1 = tk.Frame(access_container, bg='#e0f2fe', height=60)
        bg_frame1.pack(fill='x', pady=(0, 10))
        bg_frame1.pack_propagate(False)
        
        bg_frame2 = tk.Frame(access_container, bg='#f0f9ff', height=40)
        bg_frame2.pack(fill='x', pady=(0, 10))
        bg_frame2.pack_propagate(False)
        
        bg_frame3 = tk.Frame(access_container, bg='#f8fafc', height=30)
        bg_frame3.pack(fill='x', pady=(0, 20))
        bg_frame3.pack_propagate(False)
        
        # Header with premium styling and subtle pattern
        header_frame = tk.Frame(access_container, bg='#ffffff')
        header_frame.pack(fill='x', pady=(0, 40))
        
        # Add subtle decorative elements
        decor_frame = tk.Frame(header_frame, bg='#ffffff', height=3)
        decor_frame.pack(fill='x', pady=(0, 15))
        
        # Create decorative line with gradient effect
        line1 = tk.Frame(decor_frame, bg='#3b82f6', height=1)
        line1.pack(fill='x', padx=100, pady=1)
        line2 = tk.Frame(decor_frame, bg='#60a5fa', height=1)
        line2.pack(fill='x', padx=120, pady=1)
        line3 = tk.Frame(decor_frame, bg='#93c5fd', height=1)
        line3.pack(fill='x', padx=140, pady=1)
        
        # Premium title with elegant styling
        welcome_title = tk.Label(header_frame, text="Welcome to Heart Disease Analysis", 
                                font=("Georgia", 24, "bold"), fg='#1e40af', bg='#ffffff')
        welcome_title.pack(pady=(10, 10))
        
        welcome_subtitle = tk.Label(header_frame, text="AI-Powered Medical Intelligence Platform", 
                                   font=("Georgia", 12), fg='#3b82f6', bg='#ffffff')
        welcome_subtitle.pack(pady=(0, 20))
        
        # Access options container with premium design
        options_frame = tk.Frame(access_container, bg='#f8fafc')
        options_frame.pack(expand=True, fill="both")
        
        # Create three main access buttons with premium styling
        self.create_premium_login_button(options_frame)
        self.create_premium_register_button(options_frame)
        self.create_premium_guest_button(options_frame)
        
        # Premium footer with subtle pattern
        footer_frame = tk.Frame(access_container, bg='#f8fafc', height=40)
        footer_frame.pack(fill='x', side='bottom')
        footer_frame.pack_propagate(False)
        
        # Add subtle footer decoration
        footer_decor = tk.Frame(footer_frame, bg='#f8fafc', height=2)
        footer_decor.pack(fill='x', pady=(5, 0))
        
        # Create footer decorative line
        footer_line1 = tk.Frame(footer_decor, bg='#93c5fd', height=1)
        footer_line1.pack(fill='x', padx=140, pady=1)
        footer_line2 = tk.Frame(footer_decor, bg='#60a5fa', height=1)
        footer_line2.pack(fill='x', padx=120, pady=1)
        footer_line3 = tk.Frame(footer_decor, bg='#3b82f6', height=1)
        footer_line3.pack(fill='x', padx=100, pady=1)
        
        footer_label = tk.Label(footer_frame, text="⚡ AI-Enhanced • Secure • Premium Experience ⚡", 
                               font=('Georgia', 10), fg='#3b82f6', bg='#f8fafc')
        footer_label.pack(expand=True)
    
    def create_premium_login_button(self, parent):
        """Create a premium login button with elegant effects and background"""
        # Login button container with premium shadow effect
        login_container = tk.Frame(parent, bg='#f8fafc')
        login_container.pack(fill='x', pady=12, padx=30)
        
        # Add subtle background pattern
        pattern_frame = tk.Frame(login_container, bg='#f0f9ff', height=2)
        pattern_frame.pack(fill='x', pady=(0, 3))
        
        # Shadow frame for depth effect
        shadow_frame = tk.Frame(login_container, bg='#dbeafe', relief='flat', bd=0)
        shadow_frame.pack(fill='x', padx=3, pady=3)
        
        # Main button frame with premium gradient effect
        button_frame = tk.Frame(shadow_frame, bg='#ffffff', relief='flat', bd=0)
        button_frame.pack(fill='x')
        
        # Premium login button with elegant styling
        login_btn = tk.Button(button_frame, text="🔑 LOGIN", command=self.show_login_window,
                             font=('Georgia', 14, 'bold'), bg='#ffffff', fg='#1e40af', 
                             relief='flat', bd=0, cursor='hand2', height=2, width=20,
                             activebackground='#eff6ff', activeforeground='#3b82f6')
        login_btn.pack(pady=15)
        
        # Login description with premium typography
        login_desc = tk.Label(button_frame, text="Access your existing account", 
                             font=('Georgia', 10), fg='#6b7280', bg='#ffffff')
        login_desc.pack(pady=(0, 15))
        
        # Add hover effect with premium glow
        def on_enter(e):
            login_btn.config(bg='#eff6ff', fg='#3b82f6')
            button_frame.config(bg='#eff6ff')
        def on_leave(e):
            login_btn.config(bg='#ffffff', fg='#1e40af')
            button_frame.config(bg='#ffffff')
        login_btn.bind("<Enter>", on_enter)
        login_btn.bind("<Leave>", on_leave)
        
    def create_premium_register_button(self, parent):
        """Create a premium register button with elegant effects and background"""
        # Register button container with premium shadow effect
        register_container = tk.Frame(parent, bg='#f8fafc')
        register_container.pack(fill='x', pady=12, padx=30)
        
        # Add subtle background pattern
        pattern_frame = tk.Frame(register_container, bg='#fdf2f8', height=2)
        pattern_frame.pack(fill='x', pady=(0, 3))
        
        # Shadow frame for depth effect
        shadow_frame = tk.Frame(register_container, bg='#fce7f3', relief='flat', bd=0)
        shadow_frame.pack(fill='x', padx=3, pady=3)
        
        # Main button frame with premium gradient effect
        button_frame = tk.Frame(shadow_frame, bg='#ffffff', relief='flat', bd=0)
        button_frame.pack(fill='x')
        
        # Premium register button with elegant styling
        register_btn = tk.Button(button_frame, text="📝 REGISTER", command=self.show_register_window,
                                font=('Georgia', 14, 'bold'), bg='#ffffff', fg='#be185d',
                                relief='flat', bd=0, cursor='hand2', height=2, width=20,
                                activebackground='#fdf2f8', activeforeground='#ec4899')
        register_btn.pack(pady=15)
        
        # Register description with premium typography
        register_desc = tk.Label(button_frame, text="Create a new account", 
                                font=('Georgia', 10), fg='#6b7280', bg='#ffffff')
        register_desc.pack(pady=(0, 15))
        
        # Add hover effect with premium glow
        def on_enter(e):
            register_btn.config(bg='#fdf2f8', fg='#ec4899')
            button_frame.config(bg='#fdf2f8')
        def on_leave(e):
            register_btn.config(bg='#ffffff', fg='#be185d')
            button_frame.config(bg='#ffffff')
        register_btn.bind("<Enter>", on_enter)
        register_btn.bind("<Leave>", on_leave)
        
    def create_premium_guest_button(self, parent):
        """Create a premium guest button with elegant effects and background"""
        # Guest button container with premium shadow effect
        guest_container = tk.Frame(parent, bg='#f8fafc')
        guest_container.pack(fill='x', pady=12, padx=30)
        
        # Add subtle background pattern
        pattern_frame = tk.Frame(guest_container, bg='#f0fdf4', height=2)
        pattern_frame.pack(fill='x', pady=(0, 3))
        
        # Shadow frame for depth effect
        shadow_frame = tk.Frame(guest_container, bg='#dcfce7', relief='flat', bd=0)
        shadow_frame.pack(fill='x', padx=3, pady=3)
        
        # Main button frame with premium gradient effect
        button_frame = tk.Frame(shadow_frame, bg='#ffffff', relief='flat', bd=0)
        button_frame.pack(fill='x')
        
        # Premium guest button with elegant styling
        guest_btn = tk.Button(button_frame, text="👤 GUEST ACCESS", command=self.show_guest_window,
                             font=('Georgia', 14, 'bold'), bg='#ffffff', fg='#15803d',
                             relief='flat', bd=0, cursor='hand2', height=2, width=20,
                             activebackground='#f0fdf4', activeforeground='#22c55e')
        guest_btn.pack(pady=15)
        
        # Guest description with premium typography
        guest_desc = tk.Label(button_frame, text="Try without registration", 
                             font=('Georgia', 10), fg='#6b7280', bg='#ffffff')
        guest_desc.pack(pady=(0, 15))
        
        # Add hover effect with premium glow
        def on_enter(e):
            guest_btn.config(bg='#f0fdf4', fg='#22c55e')
            button_frame.config(bg='#f0fdf4')
        def on_leave(e):
            guest_btn.config(bg='#ffffff', fg='#15803d')
            button_frame.config(bg='#ffffff')
        guest_btn.bind("<Enter>", on_enter)
        guest_btn.bind("<Leave>", on_leave)
    
    def show_login_window(self):
        """Show the login window with premium design and elegant background"""
        login_window = tk.Toplevel(self.window)
        login_window.title("Login - Heart Disease Analysis")
        login_window.configure(bg='#f8fafc')
        login_window.state('zoomed')
        login_window.resizable(True, True)
        
        # Center the window
        login_window.transient(self.window)
        login_window.grab_set()
        
        # Main content frame with premium design
        main_frame = tk.Frame(login_window, bg='#f8fafc')
        main_frame.pack(expand=True, fill="both", padx=100, pady=100)
        
        # Add subtle background pattern
        bg_pattern = tk.Frame(main_frame, bg='#e0f2fe', height=20)
        bg_pattern.pack(fill='x', pady=(0, 20))
        
        # Login card with premium shadow effect
        shadow_frame = tk.Frame(main_frame, bg='#dbeafe', relief='flat', bd=0)
        shadow_frame.pack(expand=True, fill="both", padx=10, pady=10)
        
        login_card = tk.Frame(shadow_frame, bg='#ffffff', relief='flat', bd=0)
        login_card.pack(expand=True, fill="both", padx=50, pady=50)
        
        # Add subtle card decoration
        card_decor = tk.Frame(login_card, bg='#ffffff', height=3)
        card_decor.pack(fill='x', pady=(0, 20))
        
        # Create card decorative line
        card_line1 = tk.Frame(card_decor, bg='#3b82f6', height=1)
        card_line1.pack(fill='x', padx=50, pady=1)
        card_line2 = tk.Frame(card_decor, bg='#60a5fa', height=1)
        card_line2.pack(fill='x', padx=60, pady=1)
        card_line3 = tk.Frame(card_decor, bg='#93c5fd', height=1)
        card_line3.pack(fill='x', padx=70, pady=1)
        
        # Login window content
        title_label = tk.Label(login_card, text="🔑 LOGIN", 
                              font=('Georgia', 28, 'bold'), fg='#1e40af', bg='#ffffff')
        title_label.pack(pady=(20, 30))
        
        # Username field with premium styling
        tk.Label(login_card, text="Username:", 
                font=('Georgia', 14, 'bold'), bg='#ffffff', fg='#374151').pack(anchor='w', padx=80)
        username_entry = tk.Entry(login_card, font=('Georgia', 14), 
                                 bg='#ffffff', fg='#1f2937', insertbackground='#3b82f6',
                                 relief='solid', bd=2, width=30)
        username_entry.pack(pady=(8, 20))
        
        # Password field with premium styling
        tk.Label(login_card, text="Password:", 
                font=('Georgia', 14, 'bold'), bg='#ffffff', fg='#374151').pack(anchor='w', padx=80)
        password_entry = tk.Entry(login_card, show="*", font=('Georgia', 14),
                                 bg='#ffffff', fg='#1f2937', insertbackground='#3b82f6',
                                 relief='solid', bd=2, width=30)
        password_entry.pack(pady=(8, 30))
        
        # Login button with premium design
        def perform_login():
            username = username_entry.get()
            password = password_entry.get()
            self.login_username = username
            self.login_password = password
            self.login()
            login_window.destroy()
        
        login_btn = tk.Button(login_card, text="🔑 SIGN IN", command=perform_login,
                             font=('Georgia', 16, 'bold'), bg='#3b82f6', fg='#ffffff', 
                             relief='flat', bd=0, cursor='hand2', width=18, height=2,
                             activebackground='#2563eb', activeforeground='#ffffff')
        login_btn.pack(pady=(0, 20))
        
        # Cancel button with premium design
        cancel_btn = tk.Button(login_card, text="Cancel", command=login_window.destroy,
                              font=('Georgia', 12), bg='#6b7280', fg='#ffffff', 
                              relief='flat', bd=0, cursor='hand2', width=10,
                              activebackground='#4b5563', activeforeground='#ffffff')
        cancel_btn.pack(pady=(0, 30))
    
    def show_register_window(self):
        """Show the register window with premium design"""
        register_window = tk.Toplevel(self.window)
        register_window.title("Register - Heart Disease Analysis")
        register_window.configure(bg='#f8fafc')
        register_window.state('zoomed')
        register_window.resizable(True, True)
        
        # Center the window
        register_window.transient(self.window)
        register_window.grab_set()
        
        # Main content frame with premium design
        main_frame = tk.Frame(register_window, bg='#f8fafc')
        main_frame.pack(expand=True, fill="both", padx=100, pady=100)
        
        # Register card with premium shadow effect
        shadow_frame = tk.Frame(main_frame, bg='#fce7f3', relief='flat', bd=0)
        shadow_frame.pack(expand=True, fill="both", padx=10, pady=10)
        
        register_card = tk.Frame(shadow_frame, bg='#ffffff', relief='flat', bd=0)
        register_card.pack(expand=True, fill="both", padx=50, pady=50)
        
        # Register window content
        title_label = tk.Label(register_card, text="📝 REGISTER", 
                              font=('Georgia', 28, 'bold'), fg='#be185d', bg='#ffffff')
        title_label.pack(pady=(40, 30))
        
        # Username field with premium styling
        tk.Label(register_card, text="New Username:", 
                font=('Georgia', 14, 'bold'), bg='#ffffff', fg='#374151').pack(anchor='w', padx=80)
        username_entry = tk.Entry(register_card, font=('Georgia', 14), 
                                 bg='#ffffff', fg='#1f2937', insertbackground='#ec4899',
                                 relief='solid', bd=2, width=30)
        username_entry.pack(pady=(8, 20))
        
        # Password field with premium styling
        tk.Label(register_card, text="New Password:", 
                font=('Georgia', 14, 'bold'), bg='#ffffff', fg='#374151').pack(anchor='w', padx=80)
        password_entry = tk.Entry(register_card, show="*", font=('Georgia', 14),
                                 bg='#ffffff', fg='#1f2937', insertbackground='#ec4899',
                                 relief='solid', bd=2, width=30)
        password_entry.pack(pady=(8, 20))
        
        # Confirm password field with premium styling
        tk.Label(register_card, text="Confirm Password:", 
                font=('Georgia', 14, 'bold'), bg='#ffffff', fg='#374151').pack(anchor='w', padx=80)
        confirm_entry = tk.Entry(register_card, show="*", font=('Georgia', 14),
                                bg='#ffffff', fg='#1f2937', insertbackground='#ec4899',
                                relief='solid', bd=2, width=30)
        confirm_entry.pack(pady=(8, 30))
        
        # Register button with premium design
        def perform_register():
            username = username_entry.get()
            password = password_entry.get()
            confirm = confirm_entry.get()
            self.register_username = username
            self.register_password = password
            self.register_confirm = confirm
            self.register()
            register_window.destroy()
        
        register_btn = tk.Button(register_card, text="📝 CREATE ACCOUNT", command=perform_register,
                                font=('Georgia', 16, 'bold'), bg='#ec4899', fg='#ffffff',
                                relief='flat', bd=0, cursor='hand2', width=18, height=2,
                                activebackground='#db2777', activeforeground='#ffffff')
        register_btn.pack(pady=(0, 20))
        
        # Cancel button with premium design
        cancel_btn = tk.Button(register_card, text="Cancel", command=register_window.destroy,
                              font=('Georgia', 12), bg='#6b7280', fg='#ffffff', 
                              relief='flat', bd=0, cursor='hand2', width=10,
                              activebackground='#4b5563', activeforeground='#ffffff')
        cancel_btn.pack(pady=(0, 30))
    
    def show_guest_window(self):
        """Show the guest access window with premium design"""
        guest_window = tk.Toplevel(self.window)
        guest_window.title("Guest Access - Heart Disease Analysis")
        guest_window.configure(bg='#f8fafc')
        guest_window.state('zoomed')
        guest_window.resizable(True, True)
        
        # Center the window
        guest_window.transient(self.window)
        guest_window.grab_set()
        
        # Main content frame with premium design
        main_frame = tk.Frame(guest_window, bg='#f8fafc')
        main_frame.pack(expand=True, fill="both", padx=100, pady=100)
        
        # Guest card with premium shadow effect
        shadow_frame = tk.Frame(main_frame, bg='#dcfce7', relief='flat', bd=0)
        shadow_frame.pack(expand=True, fill="both", padx=10, pady=10)
        
        guest_card = tk.Frame(shadow_frame, bg='#ffffff', relief='flat', bd=0)
        guest_card.pack(expand=True, fill="both", padx=50, pady=50)
        
        # Guest window content
        title_label = tk.Label(guest_card, text="👤 GUEST ACCESS", 
                              font=('Georgia', 28, 'bold'), fg='#15803d', bg='#ffffff')
        title_label.pack(pady=(40, 30))
        
        # Guest info with premium styling
        info_label = tk.Label(guest_card, 
                             text="Welcome! You can explore the application\n"
                                  "with limited features as a guest.\n\n"
                                  "To access all features, please register\n"
                                  "for a full account.",
                             font=('Georgia', 14), bg='#ffffff', fg='#374151', justify='center')
        info_label.pack(pady=(0, 40))
        
        # Continue as guest button with premium design
        def perform_guest_access():
            self.guest_access()
            guest_window.destroy()
        
        guest_btn = tk.Button(guest_card, text="👤 CONTINUE AS GUEST", command=perform_guest_access,
                             font=('Georgia', 16, 'bold'), bg='#22c55e', fg='#ffffff',
                             relief='flat', bd=0, cursor='hand2', width=18, height=2,
                             activebackground='#16a34a', activeforeground='#ffffff')
        guest_btn.pack(pady=(0, 20))
        
        # Cancel button with premium design
        cancel_btn = tk.Button(guest_card, text="Cancel", command=guest_window.destroy,
                              font=('Georgia', 12), bg='#6b7280', fg='#ffffff', 
                              relief='flat', bd=0, cursor='hand2', width=10,
                              activebackground='#4b5563', activeforeground='#ffffff')
        cancel_btn.pack(pady=(0, 30))

    def load_users(self):
        """Load existing users from file with fallback"""
        try:
            if os.path.exists(USERS_FILE):
                with open(USERS_FILE, 'r', encoding='utf-8') as f:
                    users = json.load(f)
                    if users and isinstance(users, dict):
                        return users
        except Exception as e:
            print(f"⚠️ Warning: Could not load users from JSON: {e}")
        
        # Fallback to default users
        return {"admin": "admin", "user": "user"}

    def save_users(self, users):
        """Save users to file with error handling"""
        try:
            # Ensure the directory exists
            os.makedirs(os.path.dirname(USERS_FILE), exist_ok=True)
            
            with open(USERS_FILE, 'w', encoding='utf-8') as f:
                json.dump(users, f, indent=2, ensure_ascii=False)
            
            print(f"✅ User data saved successfully! Total users: {len(users)}")
            
        except Exception as e:
            print(f"❌ Error saving user data: {e}")
            messagebox.showwarning("Warning", f"Could not save user data: {str(e)}")

    def login(self):
        """Simple login function"""
        username = self.login_username.strip()
        password = self.login_password.strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
        
        users = self.load_users()
        
        if username in users and users[username] == password:
            if username == "admin":
                messagebox.showinfo("Login Successful", f"Welcome back, {username}!\n👨‍💼 Administrator privileges activated")
            else:
                messagebox.showinfo("Login Successful", f"Welcome back, {username}!")
            self.app.current_user = username
            
            # Don't destroy root window if we're using it
            if self.use_root:
                # Clear all widgets from root instead of destroying
                for widget in self.window.winfo_children():
                    widget.destroy()
                self.window.withdraw()  # Hide root window for dashboard
            else:
                self.window.destroy()
                
            self.app.show_dashboard(username)
        else:
            messagebox.showerror("Error", "Invalid username or password!\n\nTry: admin/admin or user/user")

    def register(self):
        """Simple registration function"""
        username = self.register_username.strip()
        password = self.register_password.strip()
        confirm_password = self.register_confirm.strip()
        
        if not username:
            messagebox.showerror("Error", "Username cannot be empty!")
            return
        
        if not password:
            messagebox.showerror("Error", "Password cannot be empty!")
            return
        
        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match!")
            return
        
        users = self.load_users()
        
        if username in users:
            messagebox.showerror("Error", "Username already exists! Please choose another.")
            return
        
        # Add new user
        users[username] = password
        self.save_users(users)
        
        messagebox.showinfo("Registration Successful", 
                           f"✅ Registration successful! Welcome, {username}!\n🎉 Your account has been created and you're now logged in!")
        
        self.app.current_user = username
        
        # Don't destroy root window if we're using it
        if self.use_root:
            # Clear all widgets from root instead of destroying
            for widget in self.window.winfo_children():
                widget.destroy()
            self.window.withdraw()  # Hide root window for dashboard
        else:
            self.window.destroy()
            
        self.app.show_dashboard(username)

    def guest_access(self):
        """Guest access function"""
        messagebox.showinfo("Guest Access", 
                           "👤 Welcome, Guest!\n💡 Note: Guest access has limited features\n💡 Register for full access and history tracking")
        self.app.current_user = "guest"
        
        # Don't destroy root window if we're using it
        if self.use_root:
            # Clear all widgets from root instead of destroying
            for widget in self.window.winfo_children():
                widget.destroy()
            self.window.withdraw()  # Hide root window for dashboard
        else:
            self.window.destroy()
            
        self.app.show_dashboard("guest")

    def toggle_theme(self):
        """Toggle between light and dark themes"""
        self.theme_manager.toggle_theme()
        self.reload_theme()