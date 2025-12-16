import tkinter as tk
from tkinter import messagebox
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../backend'))
from data_utils import get_feature_names
import os
from assets.theme import get_theme, set_theme
from PIL import Image, ImageTk
import tkinter.font as tkFont

class PredictionFormWindow:
    def __init__(self, parent, app, username):
        self.parent = parent  # Tkinter parent (root)
        self.app = app        # App instance for navigation
        self.username = username
        from assets.theme import get_theme
        self.theme = get_theme()
        self.window = tk.Toplevel(parent)
        self.window.title("Make Prediction")
        self.window.configure(bg='#f8f9fa')
        self.window.state('zoomed')
        
        self.setup_fonts()
        self.create_widgets()

    def setup_fonts(self):
        """Setup elegant fonts"""
        self.title_font = tkFont.Font(family="Georgia", size=32, weight="bold")
        self.subtitle_font = tkFont.Font(family="Segoe UI", size=16)
        self.label_font = tkFont.Font(family="Segoe UI", size=12, weight="bold")
        self.entry_font = tkFont.Font(family="Segoe UI", size=14)
        self.button_font = tkFont.Font(family="Segoe UI", size=14, weight="bold")
        self.help_font = tkFont.Font(family="Segoe UI", size=10)

    def reload_theme(self):
        self.theme = get_theme()
        self.window.configure(bg='#f8f9fa')
        for widget in self.window.winfo_children():
            widget.destroy()
        self.setup_fonts()
        self.create_widgets()

    def create_widgets(self):
        theme = self.theme
        main_container = tk.Frame(self.window, bg='#f8f9fa')
        main_container.pack(fill="both", expand=True)
        self.create_header(main_container)
        self.create_form_content(main_container)
        self.create_footer(main_container)

    def create_header(self, parent):
        """Create elegant header"""
        header_frame = tk.Frame(parent, bg='#2c3e50', height=100)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        header_content = tk.Frame(header_frame, bg='#2c3e50')
        header_content.pack(fill="both", expand=True, padx=40, pady=20)
        
        # Back button
        back_btn = tk.Button(header_content, text="← Back", command=self.back,
                            font=('Segoe UI', 12, 'bold'), bg='#34495e', fg='white',
                            activebackground='#4a6741', activeforeground='white',
                            relief='flat', bd=0, cursor='hand2', padx=15, pady=8)
        back_btn.pack(side="left")
        
        self.add_button_hover_effect(back_btn, '#34495e', '#4a6741')
        
        # Title section
        title_frame = tk.Frame(header_content, bg='#2c3e50')
        title_frame.pack(expand=True)
        
        title_label = tk.Label(title_frame, text="Heart Disease Risk Assessment", 
                              font=self.title_font, fg='white', bg='#2c3e50')
        title_label.pack()
        
        subtitle_label = tk.Label(title_frame, text="Please provide accurate medical information for precise analysis", 
                                 font=self.subtitle_font, fg='#bdc3c7', bg='#2c3e50')
        subtitle_label.pack(pady=(5, 0))

    def create_form_content(self, parent):
        """Create the main form content with elegant input fields"""
        # Create scrollable frame
        canvas = tk.Canvas(parent, bg='#f8f9fa', highlightthickness=0)
        scrollbar = tk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#f8f9fa')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Form content
        form_container = tk.Frame(scrollable_frame, bg='#f8f9fa')
        form_container.pack(fill="both", expand=True, padx=60, pady=40)
        
        # Progress indicator
        self.create_progress_indicator(form_container)
        
        # Form sections
        self.create_form_sections(form_container)
        
        # Bind mousewheel to canvas
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", on_mousewheel)

    def create_progress_indicator(self, parent):
        """Create a progress indicator showing form completion"""
        progress_frame = tk.Frame(parent, bg='white', relief='flat', bd=0, height=80)
        progress_frame.pack(fill="x", pady=(0, 30))
        progress_frame.pack_propagate(False)
        
        progress_content = tk.Frame(progress_frame, bg='white')
        progress_content.pack(expand=True, fill="both", padx=30, pady=20)
        
        # Progress title
        progress_title = tk.Label(progress_content, text="Complete the form below", 
                                 font=('Segoe UI', 16, 'bold'), fg='#2c3e50', bg='white')
        progress_title.pack()
        
        # Progress bar (visual representation)
        progress_bar_frame = tk.Frame(progress_content, bg='white')
        progress_bar_frame.pack(pady=(10, 0))
        
        steps = ["Basic Info", "Cardiovascular", "Laboratory", "Clinical"]
        for i, step in enumerate(steps):
            step_frame = tk.Frame(progress_bar_frame, bg='white')
            step_frame.pack(side="left", padx=10)
            
            # Step circle
            circle = tk.Label(step_frame, text=str(i+1), font=('Segoe UI', 10, 'bold'),
                             bg='#3498db', fg='white', width=3, height=1)
            circle.pack()
            
            # Step label
            step_label = tk.Label(step_frame, text=step, font=('Segoe UI', 9),
                                 fg='#7f8c8d', bg='white')
            step_label.pack(pady=(5, 0))
            
            # Connector line (except for last step)
            if i < len(steps) - 1:
                line = tk.Frame(progress_bar_frame, bg='#3498db', height=2, width=50)
                line.pack(side="left", pady=(15, 0))

    def create_form_sections(self, parent):
        """Create organized form sections"""
        self.entries = {}
        
        # Form sections with fields
        sections = [
            {
                "title": "👤 Basic Information",
                "fields": [
                    ("age", "Age (years)", "Enter patient's age (0-120)", (0, 120)),
                    ("sex", "Gender", "1 = Male, 0 = Female", (0, 1))
                ]
            },
            {
                "title": "❤️ Cardiovascular Assessment", 
                "fields": [
                    ("cp", "Chest Pain Type", "0=Typical Angina, 1=Atypical, 2=Non-anginal, 3=Asymptomatic", (0, 3)),
                    ("trestbps", "Resting Blood Pressure", "Systolic BP in mm Hg (50-300)", (50, 300)),
                    ("thalach", "Max Heart Rate", "Maximum heart rate achieved (50-250)", (50, 250)),
                    ("exang", "Exercise Induced Angina", "1 = Yes, 0 = No", (0, 1))
                ]
            },
            {
                "title": "🧪 Laboratory Results",
                "fields": [
                    ("chol", "Serum Cholesterol", "Cholesterol level in mg/dl (100-600)", (100, 600)),
                    ("fbs", "Fasting Blood Sugar", "1 = >120 mg/dl, 0 = ≤120 mg/dl", (0, 1)),
                    ("ca", "Major Vessels", "Number of vessels colored by fluoroscopy (0-3)", (0, 3))
                ]
            },
            {
                "title": "📋 Clinical Findings",
                "fields": [
                    ("restecg", "Resting ECG", "0=Normal, 1=ST-T abnormality, 2=LV hypertrophy", (0, 2)),
                    ("oldpeak", "ST Depression", "ST depression from exercise vs rest (0-10)", (0, 10)),
                    ("slope", "ST Segment Slope", "0=Upsloping, 1=Flat, 2=Downsloping", (0, 2)),
                    ("thal", "Thalassemia", "0=Normal, 1=Fixed defect, 2=Reversible, 3=N/A", (0, 3))
                ]
            }
        ]
        
        for section in sections:
            self.create_section(parent, section)

    def create_section(self, parent, section_data):
        """Create a form section with elegant styling"""
        # Section container
        section_frame = tk.Frame(parent, bg='white', relief='flat', bd=0)
        section_frame.pack(fill="x", pady=(0, 30))
        
        # Add subtle shadow
        shadow_frame = tk.Frame(parent, bg='#dee2e6', height=2, relief='flat', bd=0)
        shadow_frame.pack(fill="x", pady=(0, 28))
        shadow_frame.lower()
        
        # Section content
        content_frame = tk.Frame(section_frame, bg='white')
        content_frame.pack(fill="both", expand=True, padx=30, pady=25)
        
        # Section title
        title_label = tk.Label(content_frame, text=section_data["title"], 
                              font=('Segoe UI', 18, 'bold'), fg='#2c3e50', bg='white', anchor='w')
        title_label.pack(fill="x", pady=(0, 20))
        
        # Fields grid
        fields_frame = tk.Frame(content_frame, bg='white')
        fields_frame.pack(fill="x")
        
        # Configure grid columns
        for i in range(2):
            fields_frame.grid_columnconfigure(i, weight=1, pad=20)
        
        # Create fields
        for i, (field_name, display_name, help_text, range_vals) in enumerate(section_data["fields"]):
            row = i // 2
            col = i % 2
            self.create_elegant_field(fields_frame, field_name, display_name, help_text, range_vals, row, col)

    def create_elegant_field(self, parent, field_name, display_name, help_text, range_vals, row, col):
        """Create an elegant form field"""
        field_frame = tk.Frame(parent, bg='white')
        field_frame.grid(row=row, column=col, sticky="ew", padx=15, pady=15)
        
        # Label with icon
        label_frame = tk.Frame(field_frame, bg='white')
        label_frame.pack(fill="x", pady=(0, 8))
        
        label = tk.Label(label_frame, text=display_name, font=self.label_font, 
                        fg='#2c3e50', bg='white', anchor='w')
        label.pack(side="left")
        
        # Required indicator
        required_label = tk.Label(label_frame, text="*", font=self.label_font, 
                                 fg='#e74c3c', bg='white')
        required_label.pack(side="left", padx=(2, 0))
        
        # Entry container with elegant styling
        entry_container = tk.Frame(field_frame, bg='#ecf0f1', relief='flat', bd=1, height=45)
        entry_container.pack(fill='x', pady=(0, 5))
        entry_container.pack_propagate(False)
        
        # Entry field
        entry = tk.Entry(entry_container, font=self.entry_font, bg='#ecf0f1', fg='#2c3e50',
                        relief='flat', bd=0, insertbackground='#3498db')
        entry.pack(fill='both', expand=True, padx=15, pady=8)
        
        # Help text
        help_label = tk.Label(field_frame, text=help_text, font=self.help_font,
                             fg='#7f8c8c', bg='white', wraplength=400, justify="left")
        help_label.pack(fill="x", pady=(0, 10))
        
        # Store entry widget
        self.entries[field_name] = entry

    def create_footer(self, parent):
        """Footer with Predict button"""
        button_frame = tk.Frame(parent, bg='#f8f9fa')
        button_frame.pack(fill="x", side="bottom", pady=30)

        predict_btn = tk.Button(
            button_frame,
            text="Predict",
            command=self.submit,  # Calls the submit method
            font=self.button_font,
            bg='#27ae60',
            fg='white',
            activebackground='#219150',
            activeforeground='white',
            relief='flat',
            bd=0,
            cursor='hand2',
            padx=25,
            pady=12
        )
        predict_btn.pack(side="right", padx=40)

    def back(self):
        """Closes the prediction form window and returns to the previous screen."""
        self.window.destroy()
        # Show the dashboard again
        self.app.show_dashboard(self.username)

    def submit(self):
        """Collects input and shows prediction result"""
        inputs = {}
        for key, entry in self.entries.items():
            value = entry.get().strip()
            if value == "":
                messagebox.showerror("Input Error", f"Please fill in all fields. '{key}' is missing.")
                return
            # Try to convert to float (or int if possible)
            try:
                if '.' in value or 'e' in value.lower():
                    value_num = float(value)
                else:
                    value_num = int(value)
            except ValueError:
                messagebox.showerror("Input Error", f"Invalid value for '{key}': '{value}'. Please enter a number.")
                return
            inputs[key] = value_num
        # Ensure correct order for model
        ordered_features = [
            "age", "sex", "cp", "trestbps", "chol", "fbs", "restecg",
            "thalach", "exang", "oldpeak", "slope", "ca", "thal"
        ]
        # Final check: all required fields present and not blank
        missing = [f for f in ordered_features if f not in inputs or inputs[f] == '' or inputs[f] is None]
        if missing:
            messagebox.showerror("Input Error", f"Missing or blank fields: {', '.join(missing)}. Please fill in all fields.")
            print(f"[DEBUG] Missing or blank fields: {missing}")
            return
        input_list = [inputs[feature] for feature in ordered_features]
        print(f"[DEBUG] Ordered input list: {input_list}")
        self.app.show_prediction_result(self.username, input_list)

    def add_button_hover_effect(self, button, normal_bg, hover_bg):
        """Adds a hover effect to a button."""
        def on_enter(e):
            button['bg'] = hover_bg
        def on_leave(e):
            button['bg'] = normal_bg
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)