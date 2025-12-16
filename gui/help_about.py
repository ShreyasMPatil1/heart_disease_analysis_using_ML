import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import os
from assets.theme import get_theme
from PIL import Image, ImageTk

class HelpAboutWindow:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.theme = get_theme()
        self.window = tk.Toplevel(parent)
        
        # Enhanced window configuration
        self.window.title("Healthcare Analytics - Help & Documentation")
        self.window.configure(bg='#f8fafc')
        self.window.geometry("1200x800")
        self.window.resizable(True, True)
        self.window.state('zoomed')
        self.window.protocol("WM_DELETE_WINDOW", self.back_to_dashboard)
        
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
        
        self.create_widgets()

    def create_widgets(self):
        # Main container
        main_container = tk.Frame(self.window, bg=self.colors['light'])
        main_container.pack(fill="both", expand=True)
        
        # Enhanced header with gradient effect
        header_frame = tk.Frame(main_container, bg=self.colors['primary'], height=100)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        # Header content
        header_content = tk.Frame(header_frame, bg=self.colors['primary'])
        header_content.pack(fill="both", expand=True, padx=40, pady=20)
        
        # Logo and title section
        logo_title_frame = tk.Frame(header_content, bg=self.colors['primary'])
        logo_title_frame.pack(side="left", fill="y")
        
        try:
            logo_path = os.path.join(os.path.dirname(__file__), 'heart_logo.jpeg')
            logo_img = Image.open(logo_path)
            logo_img = logo_img.resize((60, 60), Image.LANCZOS)
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            logo_label = tk.Label(logo_title_frame, image=self.logo_photo, bg=self.colors['primary'])
            logo_label.pack(side="left", padx=(0, 15))
        except Exception:
            logo_label = tk.Label(logo_title_frame, text="📚", font=("Segoe UI", 36), 
                                fg=self.colors['white'], bg=self.colors['primary'])
            logo_label.pack(side="left", padx=(0, 15))
        
        # Title and subtitle
        title_container = tk.Frame(logo_title_frame, bg=self.colors['primary'])
        title_container.pack(side="left", fill="y")
        
        title_label = tk.Label(title_container, text="Help & Documentation", 
                              font=("Segoe UI", 24, "bold"), fg=self.colors['white'], 
                              bg=self.colors['primary'])
        title_label.pack(anchor="w")
        
        subtitle_label = tk.Label(title_container, text="Complete guide to Healthcare Analytics Platform", 
                                 font=("Segoe UI", 12), fg=self.colors['gray_200'], 
                                 bg=self.colors['primary'])
        subtitle_label.pack(anchor="w", pady=(5, 0))
        
        # Search functionality (visual only for now)
        search_frame = tk.Frame(header_content, bg=self.colors['primary'])
        search_frame.pack(side="right", padx=10)
        
        search_label = tk.Label(search_frame, text="🔍", font=("Segoe UI", 16), 
                               fg=self.colors['white'], bg=self.colors['primary'])
        search_label.pack(pady=15)
        
        # Content area
        content_frame = tk.Frame(main_container, bg=self.colors['light'])
        content_frame.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Enhanced tabbed interface
        self.create_enhanced_tabs(content_frame)
        
        # Bottom navigation bar
        nav_frame = tk.Frame(main_container, bg=self.colors['white'], height=80)
        nav_frame.pack(fill="x", side="bottom")
        nav_frame.pack_propagate(False)
        
        # Add subtle border
        border_frame = tk.Frame(nav_frame, bg=self.colors['gray_200'], height=1)
        border_frame.pack(fill="x")
        
        nav_content = tk.Frame(nav_frame, bg=self.colors['white'])
        nav_content.pack(fill="both", expand=True, padx=40, pady=20)
        
        # Navigation buttons
        button_frame = tk.Frame(nav_content, bg=self.colors['white'])
        button_frame.pack(side="left")
        
        back_btn = tk.Button(button_frame, text="← Back to Dashboard", 
                           command=self.back_to_dashboard,
                           font=("Segoe UI", 12, "bold"), bg=self.colors['primary'], 
                           fg=self.colors['white'], bd=0, padx=25, pady=12,
                           cursor="hand2", relief="flat",
                           activebackground=self.colors['primary_dark'])
        back_btn.pack(side="left", padx=(0, 15))
        
        logout_btn = tk.Button(button_frame, text="🚪 Logout", 
                              command=self.show_logout_popup,
                              font=("Segoe UI", 11), bg=self.colors['danger'], 
                              fg=self.colors['white'], bd=0, padx=20, pady=12,
                              cursor="hand2", relief="flat",
                              activebackground='#b91c1c')
        logout_btn.pack(side="left")
        
        # Status and info
        info_frame = tk.Frame(nav_content, bg=self.colors['white'])
        info_frame.pack(side="right")
        
        version_label = tk.Label(info_frame, text="Version 2.0 | Last Updated: 2024", 
                                font=("Segoe UI", 9), fg=self.colors['gray_600'], 
                                bg=self.colors['white'])
        version_label.pack(side="right", pady=15)

    def create_enhanced_tabs(self, parent):
        # Create custom tab container
        tab_container = tk.Frame(parent, bg=self.colors['light'])
        tab_container.pack(fill="both", expand=True, padx=30, pady=20)
        
        # Tab navigation
        tab_nav = tk.Frame(tab_container, bg=self.colors['white'], height=60)
        tab_nav.pack(fill="x")
        tab_nav.pack_propagate(False)
        
        # Add subtle shadow effect
        shadow_frame = tk.Frame(tab_nav, bg=self.colors['gray_200'], height=2)
        shadow_frame.pack(fill="x", side="bottom")
        
        # Tab buttons
        tab_buttons_frame = tk.Frame(tab_nav, bg=self.colors['white'])
        tab_buttons_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.tab_buttons = []
        self.tab_frames = {}
        
        tabs = [
            ("📖 About", "about", self.colors['info']),
            ("❓ Help Guide", "help", self.colors['success']),
            ("⚡ Features", "features", self.colors['accent']),
            ("🔧 Technical", "technical", self.colors['warning'])
        ]
        
        # Content area for tabs
        self.content_area = tk.Frame(tab_container, bg=self.colors['white'])
        self.content_area.pack(fill="both", expand=True, pady=(10, 0))
        
        # Create tab buttons and frames
        for i, (text, key, color) in enumerate(tabs):
            # Tab button
            btn = tk.Button(tab_buttons_frame, text=text, 
                           command=lambda k=key: self.switch_tab(k),
                           font=("Segoe UI", 11, "bold"), bg=color if i == 0 else self.colors['gray_100'], 
                           fg=self.colors['white'] if i == 0 else self.colors['gray_600'], 
                           bd=0, padx=20, pady=10, cursor="hand2", relief="flat")
            btn.pack(side="left", padx=(0, 5))
            self.tab_buttons.append((btn, color))
            
            # Tab content frame
            frame = tk.Frame(self.content_area, bg=self.colors['white'])
            self.tab_frames[key] = frame
            if i == 0:  # Show first tab by default
                frame.pack(fill="both", expand=True)
        
        self.active_tab = "about"
        
        # Populate tab contents
        self.populate_about_tab()
        self.populate_help_tab()
        self.populate_features_tab()
        self.populate_technical_tab()

    def switch_tab(self, tab_key):
        # Hide current tab
        if self.active_tab in self.tab_frames:
            self.tab_frames[self.active_tab].pack_forget()
        
        # Update button styles
        for i, (btn, color) in enumerate(self.tab_buttons):
            if ['about', 'help', 'features', 'technical'][i] == tab_key:
                btn.configure(bg=color, fg=self.colors['white'])
            else:
                btn.configure(bg=self.colors['gray_100'], fg=self.colors['gray_600'])
        
        # Show new tab
        if tab_key in self.tab_frames:
            self.tab_frames[tab_key].pack(fill="both", expand=True)
            self.active_tab = tab_key

    def create_content_card(self, parent, title, content, icon="📄"):
        # Card container with shadow
        card_shadow = tk.Frame(parent, bg=self.colors['gray_300'])
        card_shadow.pack(fill="both", expand=True, padx=2, pady=2)
        
        card = tk.Frame(card_shadow, bg=self.colors['white'])
        card.pack(fill="both", expand=True, padx=2, pady=2)
        
        # Card header
        header = tk.Frame(card, bg=self.colors['gray_50'], height=50)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        header_content = tk.Frame(header, bg=self.colors['gray_50'])
        header_content.pack(fill="both", expand=True, padx=20, pady=10)
        
        icon_label = tk.Label(header_content, text=icon, font=("Segoe UI", 16), 
                             bg=self.colors['gray_50'])
        icon_label.pack(side="left")
        
        title_label = tk.Label(header_content, text=title, 
                              font=("Segoe UI", 14, "bold"), 
                              fg=self.colors['gray_800'], bg=self.colors['gray_50'])
        title_label.pack(side="left", padx=(10, 0))
        
        # Content area
        content_frame = tk.Frame(card, bg=self.colors['white'])
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Enhanced text widget with better styling
        text_widget = tk.Text(content_frame, wrap="word", font=("Segoe UI", 11), 
                             bg=self.colors['white'], fg=self.colors['gray_700'],
                             bd=0, relief="flat", padx=15, pady=15, spacing1=2, spacing3=2)
        
        # Custom scrollbar
        scrollbar = tk.Scrollbar(content_frame, orient="vertical", command=text_widget.yview)
        text_widget.configure(yscrollcommand=scrollbar.set)
        
        text_widget.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Configure text formatting
        text_widget.tag_configure("header", font=("Segoe UI", 13, "bold"), foreground=self.colors['primary'])
        text_widget.tag_configure("subheader", font=("Segoe UI", 12, "bold"), foreground=self.colors['gray_800'])
        text_widget.tag_configure("highlight", background=self.colors['gray_100'], foreground=self.colors['gray_800'])
        text_widget.tag_configure("code", font=("Consolas", 10), background=self.colors['gray_50'], foreground=self.colors['gray_700'])
        
        text_widget.insert(tk.END, content)
        text_widget.config(state="disabled")
        
        return card_shadow

    def populate_about_tab(self):
        content = """
🏥 HEALTHCARE ANALYTICS PLATFORM

Welcome to the most comprehensive heart disease analysis application designed for medical professionals and researchers. Our platform combines cutting-edge machine learning with an intuitive interface to provide accurate cardiovascular risk assessments.

🎯 MISSION STATEMENT
To democratize access to advanced cardiovascular risk assessment tools, enabling healthcare professionals to make data-driven decisions and improve patient outcomes through predictive analytics.

✨ KEY CAPABILITIES
• Advanced ML-powered heart disease prediction
• Comprehensive patient data management
• Interactive data visualization and analytics  
• Secure user authentication and access control
• Professional reporting and export functionality
• Real-time statistical analysis

🔬 MACHINE LEARNING ENGINE
Algorithm: Random Forest Classifier with ensemble learning
Training Data: 13 critical cardiovascular parameters
Accuracy: >85% prediction accuracy on validation set
Validation: Cross-validated using medical datasets

📊 MEDICAL PARAMETERS ANALYZED
1. Age - Patient age in years
2. Sex - Biological sex (male/female)
3. Chest Pain Type - 4 categories of cardiac symptoms
4. Resting BP - Baseline blood pressure measurement
5. Cholesterol - Serum cholesterol levels
6. Fasting Blood Sugar - Glucose metabolism indicator
7. Resting ECG - Cardiac electrical activity
8. Max Heart Rate - Exercise stress response
9. Exercise Angina - Exercise-induced chest pain
10. ST Depression - Cardiac stress marker
11. ST Slope - Exercise recovery pattern
12. Major Vessels - Coronary angiography results
13. Thalassemia - Blood disorder screening

⚠️ MEDICAL DISCLAIMER
This application is designed as a clinical decision support tool and should not replace professional medical judgment. All predictions should be validated by qualified healthcare providers. Not intended for direct patient diagnosis.

🏆 TECHNICAL EXCELLENCE
• Built with enterprise-grade Python frameworks
• HIPAA-compliant data handling practices
• Cross-platform compatibility (Windows/Mac/Linux)
• Scalable architecture for institutional deployment
• Comprehensive audit trails and logging

📈 VERSION INFORMATION
Current Version: 2.0 Professional
Last Updated: 2024
Next Release: Q2 2024 with enhanced AI models
        """
        
        self.create_content_card(self.tab_frames["about"], "About Healthcare Analytics", content, "🏥")

    def populate_help_tab(self):
        content = """
🚀 GETTING STARTED GUIDE

STEP 1: LOGIN & AUTHENTICATION
• Launch the application from your desktop
• Enter your credentials or select "Guest Access"
• Admin users have additional management privileges
• Sessions are automatically managed for security

STEP 2: MAKING CARDIOVASCULAR PREDICTIONS
• Navigate to "Heart Disease Prediction" from dashboard
• Complete all 13 medical parameter fields
• Use the help tooltips for parameter guidance
• Click "Analyze Risk" to generate prediction
• Review results with confidence scoring

STEP 3: MANAGING PATIENT HISTORY
• Access "Patient History" to view all assessments
• Filter and search through previous predictions
• Export data to CSV for external analysis
• Delete outdated or incorrect entries

STEP 4: DATA VISUALIZATION & ANALYTICS
• Explore "Analytics Dashboard" for insights
• View ROC curves and model performance metrics
• Analyze feature correlations and importance
• Compare different ML algorithm results

📋 PARAMETER INPUT GUIDE

🔢 AGE: Enter patient age in years (18-100)
   Example: 45

👤 SEX: Select biological sex
   • 1 = Male
   • 0 = Female

💔 CHEST PAIN TYPE (CP):
   • 0 = Typical Angina (exercise-related chest pain)
   • 1 = Atypical Angina (chest pain with unusual patterns)
   • 2 = Non-Anginal Pain (chest discomfort, not heart-related)
   • 3 = Asymptomatic (no chest pain symptoms)

🩸 RESTING BLOOD PRESSURE (Trestbps):
   Systolic BP in mm Hg (90-200)
   Example: 120 (normal), 140+ (high)

🧪 SERUM CHOLESTEROL (Chol):
   Total cholesterol in mg/dl (100-400)
   Example: 200 (normal), 240+ (high)

🍯 FASTING BLOOD SUGAR (FBS):
   • 1 = >120 mg/dl (elevated)
   • 0 = ≤120 mg/dl (normal)

⚡ RESTING ECG RESULTS (RestECG):
   • 0 = Normal cardiac rhythm
   • 1 = ST-T wave abnormalities detected
   • 2 = Left ventricular hypertrophy present

❤️ MAXIMUM HEART RATE (Thalach):
   Peak heart rate during exercise (60-220)
   Example: 150 beats per minute

🏃 EXERCISE INDUCED ANGINA (Exang):
   • 1 = Yes (chest pain during exercise)
   • 0 = No (no exercise-related chest pain)

📈 ST DEPRESSION (Oldpeak):
   ST segment depression value (0.0-6.0)
   Example: 1.5 (mild depression)

📊 ST SLOPE:
   • 0 = Upsloping (normal response)
   • 1 = Flat (abnormal response)
   • 2 = Downsloping (concerning response)

🔬 MAJOR VESSELS (CA):
   Number of vessels (0-3) colored by fluoroscopy
   Higher numbers indicate more blockages

🩺 THALASSEMIA (Thal):
   • 0 = Normal blood condition
   • 1 = Fixed defect (permanent damage)
   • 2 = Reversible defect (treatable condition)
   • 3 = Not applicable/unknown

🆘 TROUBLESHOOTING

❌ Application Won't Start:
   • Verify Python 3.7+ installation
   • Install required packages: pip install -r requirements.txt
   • Check system permissions

❌ Prediction Errors:
   • Ensure all fields are completed
   • Verify numeric inputs are within valid ranges
   • Check for special characters in input fields

❌ Admin Panel Access Denied:
   • Only users with "admin" username have access
   • Contact your system administrator

❌ Graphs Not Displaying:
   • Verify matplotlib installation
   • Update graphics drivers
   • Try running as administrator

❌ Export Functionality Issues:
   • Check file permissions in target directory
   • Ensure sufficient disk space
   • Verify write access to selected folder

For technical support: support@healthcareanalytics.com
Emergency issues: Call +1-800-SUPPORT
        """
        
        self.create_content_card(self.tab_frames["help"], "Complete User Guide", content, "❓")

    def populate_features_tab(self):
        content = """
⚡ COMPREHENSIVE FEATURE OVERVIEW

🔐 USER MANAGEMENT & SECURITY
• Multi-user authentication system
• Secure password handling with encryption
• Guest access for demonstrations
• Role-based access control (Admin/User)
• Session management with auto-logout
• Audit logging for compliance

🤖 ADVANCED MACHINE LEARNING
• Random Forest Classifier with 100+ trees
• Real-time prediction with confidence scoring
• Model retraining with new datasets
• Cross-validation for accuracy verification
• Feature importance analysis
• Model performance benchmarking

📊 COMPREHENSIVE ANALYTICS
• Interactive ROC curve visualization
• Multi-model accuracy comparison
• Feature correlation heatmaps
• Statistical distribution analysis
• Prediction confidence intervals
• Historical trend analysis

📋 PATIENT DATA MANAGEMENT
• Secure patient record storage
• Comprehensive prediction history
• Advanced search and filtering
• Bulk data export (CSV/Excel)
• Data validation and error checking
• HIPAA-compliant data handling

📈 PROFESSIONAL REPORTING
• Detailed prediction reports
• Statistical summary generation
• Performance metrics export
• Clinical decision support summaries
• Customizable report templates
• Automated report scheduling

🎨 USER EXPERIENCE
• Modern, intuitive interface design
• Responsive layout for all screen sizes
• Dark/Light theme support
• Accessibility compliance (WCAG 2.1)
• Multi-language support (coming soon)
• Keyboard shortcuts for power users

🔧 ADMINISTRATIVE TOOLS
• Model retraining interface
• Dataset upload and validation
• System health monitoring
• User management dashboard
• Performance optimization tools
• Backup and recovery options

📱 INTEGRATION CAPABILITIES
• CSV/Excel data import/export
• API endpoints for integration
• Database connectivity options
• Electronic Health Record (EHR) compatibility
• Cloud storage synchronization
• Third-party analytics integration

🔍 ADVANCED SEARCH & FILTERING
• Intelligent search across all records
• Date range filtering
• Risk level categorization
• Patient demographic filtering
• Prediction accuracy sorting
• Custom query building

📊 REAL-TIME ANALYTICS
• Live prediction statistics
• Dynamic model performance metrics
• Real-time data validation
• Instant confidence scoring
• Automatic outlier detection
• Continuous learning algorithms

🛡️ ENTERPRISE SECURITY
• End-to-end data encryption
• Secure data transmission (SSL/TLS)
• Regular security audits
• Compliance with healthcare standards
• Role-based permission system
• Comprehensive audit trails

🚀 PERFORMANCE OPTIMIZATION
• Optimized for large datasets
• Multi-threading for faster processing
• Memory-efficient algorithms
• Scalable architecture design
• Automatic performance monitoring
• Resource usage optimization

🎯 UPCOMING FEATURES (Version 3.0)
• Deep Learning Neural Networks
• Real-time ECG analysis
• Mobile companion app
• Voice input capabilities
• Advanced AI recommendations
• Telemedicine integration
• Blockchain data security
• IoT device connectivity

💼 ENTERPRISE FEATURES
• Multi-tenant architecture
• Centralized user management
• Advanced reporting dashboard
• Custom branding options
• SLA monitoring and reporting
• 24/7 technical support
        """
        
        self.create_content_card(self.tab_frames["features"], "Feature Showcase", content, "⚡")

    def populate_technical_tab(self):
        content = """
🔧 TECHNICAL SPECIFICATIONS

💻 SYSTEM REQUIREMENTS

MINIMUM REQUIREMENTS:
• Operating System: Windows 10, macOS 10.14, Ubuntu 18.04
• Python Version: 3.7 or higher
• RAM: 4GB minimum, 8GB recommended
• Storage: 500MB free disk space
• Display: 1024x768 resolution minimum
• Network: Internet connection for updates

RECOMMENDED SPECIFICATIONS:
• CPU: Multi-core processor (Intel i5/AMD Ryzen 5 or better)
• RAM: 16GB for optimal performance
• Storage: SSD for faster data processing
• Display: 1920x1080 or higher resolution
• Graphics: Dedicated GPU for enhanced visualizations

📚 TECHNOLOGY STACK

CORE FRAMEWORK:
• Python 3.8+ with Tkinter GUI framework
• NumPy for numerical computations
• Pandas for data manipulation and analysis
• Scikit-learn for machine learning algorithms

MACHINE LEARNING:
• Random Forest Classifier (primary model)
• Support Vector Machine (secondary model)
• Logistic Regression (baseline model)
• Cross-validation with StratifiedKFold

DATA VISUALIZATION:
• Matplotlib for statistical plots
• Seaborn for advanced visualizations
• Plotly for interactive charts (future)
• Custom Tkinter widgets for UI graphs

IMAGE PROCESSING:
• Pillow (PIL) for image handling
• Custom image optimization algorithms
• Support for multiple image formats

FILE HANDLING:
• CSV processing with pandas
• JSON for configuration management
• Pickle for model serialization
• Custom binary formats for optimization

🏗️ ARCHITECTURE OVERVIEW

MODEL-VIEW-CONTROLLER (MVC) PATTERN:
• Models: Data handling and ML algorithms
• Views: Tkinter-based user interfaces
• Controllers: Business logic and user interactions

MODULAR DESIGN:
• auth_utils.py - Authentication and user management
• model_utils.py - Machine learning operations
• data_utils.py - Data processing and validation
• gui_components.py - Reusable UI components
• config_manager.py - Configuration handling

DATABASE ARCHITECTURE:
• CSV-based storage (current)
• SQLite integration (planned)
• PostgreSQL support (enterprise)
• Redis caching (performance optimization)

🔒 SECURITY IMPLEMENTATION

DATA PROTECTION:
• AES-256 encryption for sensitive data
• Secure password hashing (bcrypt)
• Input validation and sanitization
• SQL injection prevention
• XSS attack mitigation

ACCESS CONTROL:
• Role-based authentication
• Session token management
• Password complexity requirements
• Account lockout mechanisms
• Audit trail logging

📊 MACHINE LEARNING DETAILS

RANDOM FOREST CONFIGURATION:
• n_estimators: 100 decision trees
• max_depth: 10 levels
• min_samples_split: 2
• min_samples_leaf: 1
• random_state: 42 (reproducible results)

FEATURE ENGINEERING:
• Standardization using StandardScaler
• Missing value imputation
• Categorical encoding (Label/One-Hot)
• Feature importance ranking
• Correlation analysis

MODEL VALIDATION:
• 80/20 train-test split
• 5-fold cross-validation
• ROC-AUC evaluation metrics
• Precision-Recall analysis
• Confusion matrix generation

🚀 PERFORMANCE OPTIMIZATION

MEMORY MANAGEMENT:
• Efficient data structures
• Garbage collection optimization
• Memory usage monitoring
• Lazy loading for large datasets

PROCESSING OPTIMIZATION:
• Multi-threading for I/O operations
• Vectorized operations with NumPy
• Caching for repeated calculations
• Progressive loading for UI components

🔧 DEPLOYMENT OPTIONS

STANDALONE EXECUTABLE:
• PyInstaller for Windows executables
• py2app for macOS applications
• AppImage for Linux distributions

CLOUD DEPLOYMENT:
• Docker containerization support
• AWS/Azure deployment ready
• Kubernetes orchestration
• Auto-scaling capabilities

📋 DEVELOPMENT ENVIRONMENT

REQUIRED PACKAGES:
tkinter==8.6
numpy==1.21.0
pandas==1.3.0
scikit-learn==0.24.2
matplotlib==3.4.2
seaborn==0.11.1
Pillow==8.3.1
bcrypt==3.2.0

DEVELOPMENT TOOLS:
• Git version control
• pytest for unit testing
• Black code formatter
• Flake8 linting
• mypy type checking

🐛 DEBUGGING & LOGGING

LOGGING SYSTEM:
• Comprehensive error logging
• Performance metrics tracking
• User activity monitoring
• System health diagnostics

ERROR HANDLING:
• Graceful error recovery
• User-friendly error messages
• Automatic error reporting
• Crash dump generation

📈 MONITORING & ANALYTICS

PERFORMANCE METRICS:
• Prediction accuracy tracking
• Response time measurement
• Resource utilization monitoring
• User engagement analytics

HEALTH CHECKS:
• Database connectivity status
• Model performance validation
• System resource monitoring
• Security audit checks

For technical documentation: docs.healthcareanalytics.com
Developer API: api.healthcareanalytics.com
        """
        
        self.create_content_card(self.tab_frames["technical"], "Technical Documentation", content, "🔧")

    def back_to_dashboard(self):
        self.window.destroy()
        self.app.show_dashboard(self.app.current_user)

    def show_logout_popup(self):
        # Enhanced logout confirmation dialog
        popup = tk.Toplevel(self.window)
        popup.title("Logout Confirmation")
        popup.geometry("400x220")
        popup.configure(bg=self.colors['white'])
        popup.resizable(False, False)
        popup.grab_set()
        popup.transient(self.window)
        
        # Center the popup
        popup.geometry("+%d+%d" % (
            (popup.winfo_screenwidth() / 2 - 200),
            (popup.winfo_screenheight() / 2 - 110)
        ))
        
        # Header
        header = tk.Frame(popup, bg=self.colors['danger'], height=60)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        header_content = tk.Frame(header, bg=self.colors['danger'])
        header_content.pack(fill="both", expand=True, pady=15)
        
        icon_label = tk.Label(header_content, text="🚪", font=("Segoe UI", 24), 
                             fg=self.colors['white'], bg=self.colors['danger'])
        icon_label.pack()
        
        # Content
        content = tk.Frame(popup, bg=self.colors['white'])
        content.pack(fill="both", expand=True, padx=30, pady=20)
        
        message_label = tk.Label(content, text="Are you sure you want to logout?", 
                                font=("Segoe UI", 14, "bold"), 
                                fg=self.colors['gray_800'], bg=self.colors['white'])
        message_label.pack(pady=(10, 5))
        
        submessage_label = tk.Label(content, text="You will need to login again to access the application", 
                                   font=("Segoe UI", 10), 
                                   fg=self.colors['gray_600'], bg=self.colors['white'])
        submessage_label.pack(pady=(0, 20))
        
        # Buttons
        btn_frame = tk.Frame(content, bg=self.colors['white'])
        btn_frame.pack(pady=10)
        
        confirm_btn = tk.Button(btn_frame, text="✓ Confirm Logout", 
                               command=lambda: self.confirm_logout(popup),
                               font=("Segoe UI", 11, "bold"), bg=self.colors['danger'], 
                               fg=self.colors['white'], bd=0, padx=20, pady=10,
                               cursor="hand2", relief="flat",
                               activebackground='#b91c1c')
        confirm_btn.pack(side="left", padx=(0, 10))

        cancel_btn = tk.Button(btn_frame, text="✕ Cancel", 
                              command=popup.destroy,
                              font=("Segoe UI", 11, "bold"), bg=self.colors['gray_600'], 
                              fg=self.colors['white'], bd=0, padx=20, pady=10,
                              cursor="hand2", relief="flat",
                              activebackground=self.colors['gray_700'])
        cancel_btn.pack(side="left", padx=(10, 0))

    def confirm_logout(self, popup):
        popup.destroy()
        self.window.destroy()
        # Add your logout logic here
        if hasattr(self.app, 'logout'):
            self.app.logout()
        else:
            # Fallback to showing login window
            self.app.show_login()