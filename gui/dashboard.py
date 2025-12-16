import tkinter as tk
from tkinter import messagebox, ttk
import os
from assets.theme import get_theme, set_theme, _theme_manager
from PIL import Image, ImageTk, ImageFilter, ImageEnhance
import tkinter.font as tkFont
import threading
import time
from gui.appointment_booking import AppointmentBookingWindow
from gui.medication_management import MedicationManagementWindow

class DashboardWindow:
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
        self.window.title("Dashboard - Heart Disease Analysis")
        self.window.configure(bg=self.theme['main_bg'])
        self.window.state('zoomed')
        self.window.lift()
        self.window.focus_force()
        self.window.deiconify()
        
        self.setup_fonts()
        self.create_widgets()

    def setup_fonts(self):
        """Setup premium fonts for the dashboard"""
        self.title_font = tkFont.Font(family="Segoe UI", size=36, weight="bold")
        self.subtitle_font = tkFont.Font(family="Segoe UI", size=16)
        self.card_title_font = tkFont.Font(family="Segoe UI", size=20, weight="bold")
        self.card_desc_font = tkFont.Font(family="Segoe UI", size=13)
        self.user_font = tkFont.Font(family="Segoe UI", size=15, weight="bold")
        self.button_font = tkFont.Font(family="Segoe UI", size=13, weight="bold")
        self.small_font = tkFont.Font(family="Segoe UI", size=11)
        self.large_icon_font = tkFont.Font(family="Segoe UI", size=48)

    def create_widgets(self):
        """Create premium dashboard layout with clear visibility"""
        # Main container with clean background
        main_container = tk.Frame(self.window, bg=self.theme['main_bg'])
        main_container.pack(fill="both", expand=True)
        
        # Header section with premium design
        self.create_premium_header(main_container)
        
        # Dashboard content with clear layout
        content_frame = tk.Frame(main_container, bg=self.theme['main_bg'])
        content_frame.pack(fill="both", expand=True, padx=40, pady=20)
        
        # Welcome section with premium styling
        self.create_premium_welcome_section(content_frame)
        
        # Features grid with premium cards
        self.create_premium_features_grid(content_frame)
        
        # Footer section with premium design
        self.create_premium_footer(main_container)

    def create_elegant_background(self, parent):
        """Create elegant background with subtle gradient effect"""
        # Primary gradient layer
        bg_frame1 = tk.Frame(parent, bg='#e8f2f8', height=60)
        bg_frame1.pack(fill='x', pady=(0, 0))
        bg_frame1.pack_propagate(False)
        
        # Secondary gradient layer
        bg_frame2 = tk.Frame(parent, bg='#f0f6fa', height=40)
        bg_frame2.pack(fill='x', pady=(0, 0))
        bg_frame2.pack_propagate(False)
        
        # Final blend layer
        bg_frame3 = tk.Frame(parent, bg='#f8fafc', height=20)
        bg_frame3.pack(fill='x', pady=(0, 0))
        bg_frame3.pack_propagate(False)
    
    def create_pattern_overlay(self, parent):
        """Create subtle pattern overlay for visual depth"""
        # Simple decorative frame
        pattern_frame = tk.Frame(parent, bg='#f8fafc', height=50)
        pattern_frame.pack(fill='x', pady=(0, 10))
        pattern_frame.pack_propagate(False)

    def create_premium_header(self, parent):
        """Create premium header with clear visibility"""
        # Header container with clean styling
        header_container = tk.Frame(parent, bg=self.theme['main_bg'])
        header_container.pack(fill="x", padx=30, pady=20)
        
        # Simple header with subtle shadow
        header_frame = tk.Frame(header_container, bg='#ffffff', relief='flat', bd=0)
        header_frame.pack(fill="x", padx=2, pady=2)
        
        # Add subtle border for definition
        header_frame.configure(highlightbackground='#e2e8f0', highlightthickness=1)
        
        # Header content
        header_content = tk.Frame(header_frame, bg='#ffffff')
        header_content.pack(fill="both", expand=True, padx=30, pady=20)
        
        # Left side - Logo and title
        left_frame = tk.Frame(header_content, bg='#ffffff')
        left_frame.pack(side="left", fill="y")
        
        # Logo with clear styling
        try:
            logo_path = os.path.join(os.path.dirname(__file__), 'heart_logo.jpeg')
            logo_img = Image.open(logo_path)
            logo_img = logo_img.resize((70, 70), Image.LANCZOS)
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            logo_label = tk.Label(left_frame, image=self.logo_photo, bg='#ffffff')
            logo_label.pack(side="left", padx=(0, 20))
        except Exception as e:
            logo_label = tk.Label(left_frame, text="♥", font=("Georgia", 48, "bold"), 
                                 fg='#e74c3c', bg='#ffffff')
            logo_label.pack(side="left", padx=(0, 20))
        
        title_frame = tk.Frame(left_frame, bg='#ffffff')
        title_frame.pack(side="left", fill="y")
        
        title_label = tk.Label(title_frame, text="Heart Disease Analysis", 
                              font=self.title_font, fg='#1e40af', bg='#ffffff')
        title_label.pack(anchor="w")
        
        subtitle_label = tk.Label(title_frame, text="AI-Powered Medical Intelligence Platform", 
                                 font=('Georgia', 14), fg='#3b82f6', bg='#ffffff')
        subtitle_label.pack(anchor="w")
        
        # Right side - User info and controls
        right_frame = tk.Frame(header_content, bg='#ffffff')
        right_frame.pack(side="right", fill="y")
        
        # User welcome with clear styling
        user_label = tk.Label(right_frame, text=f"Welcome, {self.username}! 👋", 
                             font=self.user_font, fg='#1e40af', bg='#ffffff')
        user_label.pack(anchor="e", pady=(0, 5))
        
        # User role indicator
        if self.username == "admin":
            role_label = tk.Label(right_frame, text="👨‍💼 Administrator", 
                                 font=('Georgia', 12), fg='#dc2626', bg='#ffffff')
        elif self.username == "guest":
            role_label = tk.Label(right_frame, text="👤 Guest User", 
                                 font=('Georgia', 12), fg='#059669', bg='#ffffff')
        else:
            role_label = tk.Label(right_frame, text="👤 Registered User", 
                                 font=('Georgia', 12), fg='#3b82f6', bg='#ffffff')
        role_label.pack(anchor="e")
        
        # Logout button with clear styling
        logout_btn = tk.Button(right_frame, text="🚪 Logout", command=self.logout,
                              font=self.button_font, bg='#ef4444', fg='white',
                              relief='flat', bd=0, cursor='hand2', padx=15, pady=8)
        logout_btn.pack(anchor="e", pady=(10, 0))
        
        # Add hover effect
        def on_enter(e):
            logout_btn.config(bg='#dc2626')
        def on_leave(e):
            logout_btn.config(bg='#ef4444')
        logout_btn.bind("<Enter>", on_enter)
        logout_btn.bind("<Leave>", on_leave)

    def create_premium_welcome_section(self, parent):
        """Create premium welcome section with clear visibility"""
        # Welcome container with clean design
        welcome_container = tk.Frame(parent, bg=self.theme['main_bg'])
        welcome_container.pack(fill="x", pady=(0, 25))
        
        # Welcome card with clear border
        welcome_card = tk.Frame(welcome_container, bg='#ffffff', relief='flat', bd=0)
        welcome_card.pack(fill="x", padx=2, pady=2)
        
        # Add clear border for definition
        welcome_card.configure(highlightbackground='#e2e8f0', highlightthickness=1)
        
        welcome_content = tk.Frame(welcome_card, bg='#ffffff')
        welcome_content.pack(fill="x", padx=30, pady=25)
        
        # Welcome content
        welcome_title = tk.Label(welcome_content, text="🏠 Medical Dashboard", 
                                font=self.title_font, fg='#1e40af', bg='#ffffff')
        welcome_title.pack(pady=(0, 10))
        
        welcome_desc = tk.Label(welcome_content, 
                               text="Access advanced heart disease analysis tools and insights.\nChoose a feature below to get started.",
                               font=self.subtitle_font, fg='#6b7280', bg='#ffffff', justify='center')
        welcome_desc.pack(pady=(0, 15))
        
        # Add clear accent line
        accent_frame = tk.Frame(welcome_content, bg='#ffffff', height=4)
        accent_frame.pack(fill='x', pady=(0, 10))
        
        # Create clear accent line
        accent_line = tk.Frame(accent_frame, bg='#3b82f6', height=3)
        accent_line.pack(fill='x', padx=150, pady=1)

    def create_premium_features_grid(self, parent):
        """Create premium features grid with clear visibility"""
        # Features container
        features_container = tk.Frame(parent, bg=self.theme['main_bg'])
        features_container.pack(fill="both", expand=True)
        
        # Features title with clear styling
        features_title = tk.Label(features_container, text="🔬 Available Features", 
                                 font=self.card_title_font, fg=self.theme['accent'], bg=self.theme['main_bg'])
        features_title.pack(pady=(0, 25))
        
        # Features grid with proper layout
        features_frame = tk.Frame(features_container, bg=self.theme['main_bg'])
        features_frame.pack(fill="both", expand=True)
        
        # Create premium feature cards
        features = [
            {
                "title": "🔮 Make Prediction",
                "description": "Enter medical data for heart disease risk assessment",
                "color": "#3b82f6",
                "command": self.open_prediction
            },
            {
                "title": "📅 Appointment Booking",
                "description": "Book and view your doctor appointments",
                "color": "#f59e42",
                "command": self.open_appointment_booking
            },
            {
                "title": "💊 Medication Management",
                "description": "Track and manage your medications",
                "color": "#10b981",
                "command": self.open_medication_management
            },
            {
                "title": "📊 View History",
                "description": "See your previous predictions and results",
                "color": "#059669",
                "command": self.open_history
            },
            {
                "title": "📈 View Analytics",
                "description": "Dataset statistics and insights",
                "color": "#7c3aed",
                "command": self.open_graphs
            },
            {
                "title": "⚙️ Admin Panel",
                "description": "System management and configuration",
                "color": "#dc2626",
                "command": self.open_admin,
                "admin_only": True
            },
            {
                "title": "❓ Help & About",
                "description": "Application information and support",
                "color": "#ea580c",
                "command": self.open_help
            }
        ]
        
        # Create feature cards in a responsive grid
        row = 0
        col = 0
        max_cols = 3  # Maximum 3 cards per row
        
        for i, feature in enumerate(features):
            if feature.get("admin_only", False) and self.username != "admin":
                continue
                
            # Create card
            card_container = self.create_premium_feature_card(features_frame, feature, i)
            
            # Position card in grid with more spacing
            card_container.grid(row=row, column=col, padx=15, pady=15, sticky="nsew")
            
            # Update grid position
            col += 1
            if col >= max_cols:
                col = 0
                row += 1
        
        # Configure grid weights for responsive layout
        for i in range(max_cols):
            features_frame.grid_columnconfigure(i, weight=1)
        for i in range(row + 1):
            features_frame.grid_rowconfigure(i, weight=1)

    def create_premium_feature_card(self, parent, feature, index):
        """Create a premium feature card with clear visibility"""
        # Card container with clear design
        card_container = tk.Frame(parent, bg=self.theme['main_bg'])
        
        # Main card with clear border
        card = tk.Frame(card_container, bg=self.theme['card_bg'], relief='flat', bd=0)
        card.pack(fill="both", expand=True, padx=2, pady=2)
        
        # Add clear border for definition
        card.configure(highlightbackground=self.theme['card_border'], highlightthickness=1)
        
        # Card content with more padding
        card_content = tk.Frame(card, bg=self.theme['card_bg'])
        card_content.pack(fill="both", expand=True, padx=25, pady=25)
        
        # Card content
        title_label = tk.Label(card_content, text=feature["title"], 
                              font=self.card_title_font, fg=feature["color"], bg=self.theme['card_bg'])
        title_label.pack(pady=(0, 12))
        
        desc_label = tk.Label(card_content, text=feature["description"], 
                             font=self.card_desc_font, fg=self.theme['desc_fg'], bg=self.theme['card_bg'], 
                             wraplength=220, justify='center')
        desc_label.pack(pady=(0, 25))
        
        # Action button with clear styling
        action_btn = tk.Button(card_content, text="Open →", command=feature["command"],
                              font=self.button_font, bg=feature["color"], fg='white',
                              relief='flat', bd=0, cursor='hand2', padx=25, pady=10)
        action_btn.pack()
        
        # Make card clickable
        self.make_clickable(card, feature["command"])
        
        # Add hover effects
        self.add_premium_card_hover_effect(card, card_container, feature["color"])
        self.add_button_hover_effect(action_btn, feature["color"], self.darken_color(feature["color"]))
        
        return card_container

    def add_premium_card_hover_effect(self, card, card_container, color):
        """Add premium hover effect to card"""
        def on_enter(event):
            card.config(bg=self.theme['main_bg'])
            card.configure(highlightbackground=color, highlightthickness=2)
        def on_leave(event):
            card.config(bg=self.theme['card_bg'])
            card.configure(highlightbackground=self.theme['card_border'], highlightthickness=1)
        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)

    def create_premium_footer(self, parent):
        """Create premium footer with clear visibility"""
        # Footer container
        footer_container = tk.Frame(parent, bg=self.theme['main_bg'])
        footer_container.pack(fill="x", side="bottom", padx=30, pady=15)
        
        # Footer card with clear border
        footer_frame = tk.Frame(footer_container, bg=self.theme['card_bg'], relief='flat', bd=0)
        footer_frame.pack(fill="x", padx=2, pady=2)
        
        # Add clear border for definition
        footer_frame.configure(highlightbackground=self.theme['card_border'], highlightthickness=1)
        
        footer_content = tk.Frame(footer_frame, bg=self.theme['card_bg'])
        footer_content.pack(fill="x", padx=30, pady=15)
        
        # Footer content
        footer_label = tk.Label(footer_content, text="⚡ AI-Enhanced • Secure • Premium Experience ⚡", 
                               font=('Georgia', 10), fg=self.theme['accent'], bg=self.theme['card_bg'])
        footer_label.pack()
        
        # Add clear accent line
        accent_frame = tk.Frame(footer_content, bg='#ffffff', height=3)
        accent_frame.pack(fill='x', pady=(10, 0))
        
        # Create clear accent line
        accent_line = tk.Frame(accent_frame, bg='#3b82f6', height=2)
        accent_line.pack(fill='x', padx=150, pady=1)

    def make_clickable(self, widget, command):
        """Make widget and all its children clickable"""
        widget.bind("<Button-1>", lambda e: command())
        for child in widget.winfo_children():
            self.make_clickable(child, command)

    def add_button_hover_effect(self, button, normal_color, hover_color):
        """Add hover effects to buttons"""
        def on_enter(event):
            button.configure(bg=hover_color)
        def on_leave(event):
            button.configure(bg=normal_color)
        button.bind('<Enter>', on_enter)
        button.bind('<Leave>', on_leave)

    def darken_color(self, hex_color):
        """Darken a hex color for hover effects"""
        color_map = {
            "#3b82f6": "#2563eb",
            "#059669": "#047857", 
            "#7c3aed": "#6d28d9",
            "#dc2626": "#b91c1c",
            "#ea580c": "#c2410c",
            "#ef4444": "#dc2626"
        }
        return color_map.get(hex_color, hex_color)

    def reload_theme(self):
        """Reload theme and recreate widgets"""
        self.theme = self.theme_manager.get_theme()
        for widget in self.window.winfo_children():
            widget.destroy()
        self.create_widgets()

    def toggle_theme(self):
        self.theme_manager.toggle_theme()
        self.reload_theme()
        
    def refresh_theme(self):
        """Method to explicitly refresh theme when needed"""
        self.reload_theme()

    def open_prediction(self):
        self.window.withdraw()  # Hide dashboard
        self.app.show_prediction_form(self.username)
        
    def open_history(self):
        self.window.withdraw()  # Hide dashboard
        self.app.show_history(self.username)
        
    def open_graphs(self):
        self.window.withdraw()  # Hide dashboard
        self.app.show_graphs()
        
    def open_admin(self):
        if self.username == "admin":
            self.window.withdraw()  # Hide dashboard
            self.app.show_admin()
        else:
            self.show_elegant_error("Access Denied", "Only admin users can access the admin panel.")
    
    def open_settings(self):
        """Placeholder for settings - you can implement this"""
        self.show_elegant_info("Coming Soon", "Settings panel will be available in the next update.")
            
    def open_help(self):
        self.window.withdraw()  # Hide dashboard
        self.app.show_help()
    
    def show_elegant_error(self, title, message):
        """Show error with elegant styling"""
        self.show_elegant_dialog(title, message, "⚠", "#e74c3c")
    
    def show_elegant_info(self, title, message):
        """Show info with elegant styling"""
        self.show_elegant_dialog(title, message, "ℹ", "#3498db")
    
    def show_elegant_dialog(self, title, message, icon, color):
        """Show dialog with elegant styling"""
        dialog = tk.Toplevel(self.window)
        dialog.title(title)
        dialog.geometry("400x200")
        dialog.configure(bg='#ffffff')
        dialog.resizable(False, False)
        dialog.transient(self.window)
        dialog.grab_set()
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
        y = (dialog.winfo_screenheight() // 2) - (200 // 2)
        dialog.geometry(f"400x200+{x}+{y}")
        
        # Dialog content
        icon_label = tk.Label(dialog, text=icon, font=("Georgia", 48), 
                             fg=color, bg='#ffffff')
        icon_label.pack(pady=(20, 10))
        
        title_label = tk.Label(dialog, text=title, font=("Georgia", 18, "bold"), 
                              fg='#2c3e50', bg='#ffffff')
        title_label.pack(pady=(0, 10))
        
        message_label = tk.Label(dialog, text=message, font=("Georgia", 12), 
                                fg='#7f8c8d', bg='#ffffff', wraplength=350, justify='center')
        message_label.pack(pady=(0, 20))
        
        ok_btn = tk.Button(dialog, text="OK", command=dialog.destroy,
                          font=("Georgia", 12, "bold"), bg=color, fg='white',
                          relief='flat', bd=0, cursor='hand2', padx=30, pady=8)
        ok_btn.pack()
        
        self.add_button_hover_effect(ok_btn, color, self.darken_color(color))
        
    def logout(self):
        # Use a simple messagebox for logout confirmation
        result = messagebox.askyesno("Confirm Logout", "Are you sure you want to logout?")
        
        if result:
            # Reset current user first
            self.app.current_user = None
            # Reset dashboard window reference
            self.app.dashboard_window = None
            # Destroy dashboard window
            self.window.destroy()
            # Show welcome screen
            self.app.show_welcome()
    
    def show(self):
        # Don't reload theme when returning from other windows to preserve colors
        self.window.state('zoomed')
        self.window.deiconify()
        self.window.lift()
        self.window.focus_force()

    def _features_text(self):
        """
        This is a multi-line string
        that was never closed.
        """
        return """
        🔬 Make Prediction
        Enter medical data for heart disease risk assessment using advanced machine learning algorithms.
        
        📊 View History
        Access your previous predictions and track health trends over time.
        
        📈 View Analytics
        Explore data visualizations and statistical insights from the dataset.
        
        ⚙️ Admin Panel
        Manage models, datasets, and system configuration (admin only).
        
        ❓ Help & About
        Get assistance and learn about application features.
        """

    def open_appointment_booking(self):
        try:
            self.window.withdraw()  # Hide dashboard
            appointment_window = AppointmentBookingWindow(self.window, self.username)
            # Pass the dashboard reference to the appointment window
            appointment_window.dashboard_ref = self
        except Exception as e:
            self.show_elegant_error("Error", f"Failed to open Appointment Booking: {e}")

    def open_medication_management(self):
        try:
            self.window.withdraw()  # Hide dashboard
            medication_window = MedicationManagementWindow(self.window, self.username)
            # Pass the dashboard reference to the medication window
            medication_window.dashboard_ref = self
        except Exception as e:
            self.show_elegant_error("Error", f"Failed to open Medication Management: {e}")

