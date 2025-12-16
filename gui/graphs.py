import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../backend'))
from data_utils import load_heart_data
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_curve, roc_auc_score
from assets.theme import get_theme

class GraphsWindow:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.status_var = tk.StringVar()  # <-- Add this line
        self.theme = get_theme()
        self.window = tk.Toplevel(parent)
        self.window.title("Medical Analytics Dashboard - Graphs & Statistics")
        self.window.configure(bg='#f8f9fa')
        self.window.state('zoomed')
        self.window.resizable(True, True)
        
        # Set matplotlib style for professional plots
        plt.style.use('seaborn-v0_8-whitegrid')
        self.setup_plot_styling()
        self.create_enhanced_widgets()

    def setup_plot_styling(self):
        """Configure matplotlib for professional medical dashboard styling"""
        plt.rcParams.update({
            'font.family': 'serif',
            'font.serif': ['Georgia', 'Times New Roman', 'serif'],
            'font.size': 11,
            'axes.titlesize': 14,
            'axes.labelsize': 12,
            'xtick.labelsize': 10,
            'ytick.labelsize': 10,
            'legend.fontsize': 10,
            'figure.titlesize': 16,
            'axes.spines.top': False,
            'axes.spines.right': False,
            'axes.grid': True,
            'grid.alpha': 0.3,
            'axes.facecolor': '#fafbfc',
            'figure.facecolor': 'white'
        })

    def create_enhanced_widgets(self):
        # Enhanced color scheme for medical analytics
        colors = {
            'primary': '#2c3e50',      # Dark blue-gray
            'secondary': '#34495e',     # Medium blue-gray  
            'accent': '#3498db',        # Professional blue
            'success': '#27ae60',       # Medical green
            'warning': '#f39c12',       # Alert orange
            'danger': '#e74c3c',        # Critical red
            'info': '#17a2b8',         # Information blue
            'light': '#ecf0f1',         # Light background
            'white': '#ffffff',
            'text_dark': '#2c3e50',
            'text_light': '#7f8c8d',
            'chart_blue': '#3498db',
            'chart_red': '#e74c3c', 
            'chart_green': '#27ae60',
            'chart_orange': '#f39c12',
            'chart_purple': '#9b59b6',
            'shadow': '#bdc3c7'
        }
        
        # Main container with enhanced styling
        main_container = tk.Frame(self.window, bg='#f8f9fa', relief='flat')
        main_container.pack(fill="both", expand=True, padx=25, pady=25)
        
        # Create elegant shadow effect
        shadow_frame = tk.Frame(main_container, bg=colors['shadow'], relief='flat')
        shadow_frame.place(x=6, y=6, relwidth=1, relheight=1)
        
        # Main content frame with professional styling
        content_frame = tk.Frame(main_container, bg=colors['white'], relief='flat', bd=0)
        content_frame.pack(fill="both", expand=True)
        
        # Enhanced Header Section
        header_frame = tk.Frame(content_frame, bg=colors['primary'], height=130, relief='flat')
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        # Gradient accent line
        accent_line = tk.Frame(header_frame, bg=colors['accent'], height=4)
        accent_line.pack(fill="x", side="bottom")
        
        # Header content container
        header_content = tk.Frame(header_frame, bg=colors['primary'])
        header_content.pack(fill="both", expand=True, padx=35, pady=25)
        
        # Logo section with enhanced styling
        logo_section = tk.Frame(header_content, bg=colors['primary'])
        logo_section.pack(side="left", fill="y")
        
        try:
            from PIL import Image, ImageTk, ImageEnhance, ImageFilter
            logo_path = os.path.join(os.path.dirname(__file__), 'heart_logo.jpeg')
            logo_img = Image.open(logo_path)
            # Enhanced logo processing
            logo_img = logo_img.resize((85, 85), Image.LANCZOS)
            enhancer = ImageEnhance.Contrast(logo_img)
            logo_img = enhancer.enhance(1.2)
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            
            # Circular logo background with analytics theme
            logo_bg = tk.Frame(logo_section, bg=colors['info'], width=110, height=110)
            logo_bg.pack(pady=10)
            logo_bg.pack_propagate(False)
            
            logo_label = tk.Label(logo_bg, image=self.logo_photo, bg=colors['info'], 
                                relief='flat', bd=0)
            logo_label.place(relx=0.5, rely=0.5, anchor='center')
            
        except Exception:
            # Fallback with enhanced analytics icon
            logo_bg = tk.Frame(logo_section, bg=colors['info'], width=110, height=110)
            logo_bg.pack(pady=10)
            logo_bg.pack_propagate(False)
            
            logo_label = tk.Label(logo_bg, text="📊", font=("Georgia", 48, "bold"), 
                                fg=colors['white'], bg=colors['info'], relief='flat')
            logo_label.place(relx=0.5, rely=0.5, anchor='center')
        
        # Enhanced title section
        title_section = tk.Frame(header_content, bg=colors['primary'])
        title_section.pack(side="left", fill="both", expand=True, padx=(35, 0))
        
        # Main title with analytics focus
        main_title = tk.Label(title_section, text="Medical Analytics Dashboard", 
                             font=("Georgia", 34, "bold"), 
                             fg=colors['white'], bg=colors['primary'])
        main_title.pack(anchor="w", pady=(10, 5))
        
        # Subtitle with professional touch
        subtitle = tk.Label(title_section, text="Advanced Statistical Analysis & Visualization", 
                           font=("Georgia", 16, "italic"), 
                           fg=colors['light'], bg=colors['primary'])
        subtitle.pack(anchor="w")
        
        # Analytics info
        info_label = tk.Label(title_section, text="📈 Interactive Charts & Model Performance Metrics", 
                            font=("Georgia", 12), 
                            fg=colors['light'], bg=colors['primary'])
        info_label.pack(anchor="w", pady=(15, 0))
        
        # Enhanced Main Content Area
        content_area = tk.Frame(content_frame, bg=colors['white'])
        content_area.pack(fill="both", expand=True)
        
        # --- Add this block ---
        # Bottom frame for actions and status bar
        bottom_frame = tk.Frame(content_frame, bg=colors['white'], height=160)  # Increased height
        bottom_frame.pack(fill="x", side="bottom")
        bottom_frame.pack_propagate(False)
        # ----------------------

        # Navigation Bar with enhanced styling - increased height for larger buttons
        nav_container = tk.Frame(content_area, bg=colors['light'], height=120)
        nav_container.pack(fill="x", padx=0, pady=0)
        nav_container.pack_propagate(False)
        
        nav_frame = tk.Frame(nav_container, bg=colors['light'])
        nav_frame.pack(expand=True, pady=15)
        
        # Enhanced navigation title
        nav_title = tk.Label(nav_frame, text="📊 Analytics Navigation", 
                           font=("Georgia", 16, "bold"), 
                           fg=colors['text_dark'], bg=colors['light'])
        nav_title.pack(pady=(5, 15))
        
        # Enhanced button styling
        button_frame = tk.Frame(nav_frame, bg=colors['light'])
        button_frame.pack()
        
        # Plot frames dictionary
        self.plot_frames = {}
        self.current_plot = None
        
        # Enhanced plot switching function
        def show_plot(plot_name, button):
            # Update button states
            for btn in self.nav_buttons:
                btn.config(bg=colors['secondary'], fg=colors['white'])
            button.config(bg=colors['accent'], fg=colors['white'])
            
            # Show selected plot
            for name, frame in self.plot_frames.items():
                frame.pack_forget()
            self.plot_frames[plot_name].pack(fill="both", expand=True, padx=20, pady=10)
            self.current_plot = plot_name
            
            # Update status
            plot_titles = {
                "roc": "ROC Curve Analysis",
                "acc": "Model Performance Comparison", 
                "corr": "Feature Correlation Analysis"
            }
            self.status_var.set(f"📊 Viewing: {plot_titles.get(plot_name, 'Analytics')}")
        
        # Enhanced navigation buttons
        self.nav_buttons = []
        
        button_configs = [
            ("📈 ROC Analysis", "roc", colors['chart_blue']),
            ("🎯 Model Performance", "acc", colors['chart_green']), 
            ("🔗 Feature Correlation", "corr", colors['chart_orange'])
        ]
        
        for text, plot_name, base_color in button_configs:
            btn = tk.Button(
                button_frame,
                text=text,
                font=("Georgia", 14, "bold"),  # Reasonable font size
                bg=colors['secondary'],
                fg=colors['white'],
                activebackground=base_color,
                activeforeground=colors['white'],
                relief='raised',  # Raised for accessibility
                bd=2,  # Border thickness
                cursor="hand2",
                padx=25,  # Horizontal padding
                pady=12,  # Vertical padding
                width=15,  # Button width
                highlightthickness=1,
                highlightbackground=colors['accent']
            )
            # Configure button command with closure
            btn.config(command=lambda p=plot_name, b=btn: show_plot(p, b))
            btn.pack(side="left", padx=12, pady=8)  # Space between buttons
            # Add hover effect for accessibility
            def make_hover(b, normal_bg=colors['secondary'], hover_bg=base_color):
                b.bind("<Enter>", lambda e: b.config(bg=hover_bg))
                b.bind("<Leave>", lambda e: b.config(bg=normal_bg))
            make_hover(btn)
            self.nav_buttons.append(btn)
        
        # Create enhanced plot frames
        self.create_roc_plot(content_area, colors)
        self.create_accuracy_plot(content_area, colors)  
        self.create_correlation_plot(content_area, colors)
        
        # Show ROC plot by default
        show_plot("roc", self.nav_buttons[0])
        
        # Bind keyboard shortcuts
        self.window.bind('<Escape>', lambda e: self.back_to_dashboard())
        self.window.bind('<Control-b>', lambda e: self.back_to_dashboard())

        # Enhanced action buttons (pack into bottom_frame)
        self.create_action_buttons(bottom_frame, colors)
        self.create_status_bar(bottom_frame, colors)
        
        # Add a prominent back button in the header
        back_btn = tk.Button(header_content, text="← Back to Dashboard", 
                            command=self.back_to_dashboard,
                            font=('Georgia', 12, 'bold'), bg=colors['danger'], fg=colors['white'],
                            activebackground=self.darken_color(colors['danger']), 
                            activeforeground=colors['white'],
                            relief='flat', bd=0, cursor='hand2', padx=20, pady=8)
        back_btn.pack(side="right", padx=(0, 20))
        
        # Add hover effect
        def on_enter(e):
            back_btn.config(bg=self.darken_color(colors['danger']))
        def on_leave(e):
            back_btn.config(bg=colors['danger'])
        back_btn.bind("<Enter>", on_enter)
        back_btn.bind("<Leave>", on_leave)

    def create_roc_plot(self, parent, colors):
        """Create enhanced ROC curve analysis"""
        roc_frame = tk.Frame(parent, bg=colors['white'])
        self.plot_frames["roc"] = roc_frame
        
        # Plot container with professional styling
        plot_container = tk.Frame(roc_frame, bg=colors['white'], relief='solid', bd=2)
        plot_container.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Enhanced plot header
        header = tk.Frame(plot_container, bg=colors['primary'], height=50)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        title_label = tk.Label(header, text="📈 ROC Curve Analysis - Model Performance Comparison", 
                             font=("Georgia", 16, "bold"), 
                             fg=colors['white'], bg=colors['primary'])
        title_label.pack(expand=True, pady=15)
        
        # Plot area
        plot_area = tk.Frame(plot_container, bg=colors['white'])
        plot_area.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Create enhanced ROC plot
        fig, ax = plt.subplots(figsize=(10, 7))
        fig.patch.set_facecolor('white')
        
        try:
            from sklearn.linear_model import LogisticRegression
            from sklearn.tree import DecisionTreeClassifier
            from sklearn.neighbors import KNeighborsClassifier
            from sklearn.svm import SVC
            
            df = load_heart_data()
            df = df[pd.to_numeric(df['age'], errors='coerce').notnull()]
            X = df.drop('target', axis=1)
            y = df['target'].astype(int)  # <-- Convert to int
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            # Enhanced model collection
            models = {
                'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
                'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
                'Decision Tree': DecisionTreeClassifier(random_state=42, max_depth=10),
                'K-Neighbors': KNeighborsClassifier(n_neighbors=5),
                'SVM': SVC(probability=True, random_state=42)
            }
            
            # Professional color palette
            model_colors = [colors['chart_blue'], colors['chart_red'], colors['chart_green'], 
                          colors['chart_orange'], colors['chart_purple']]
            
            if len(np.unique(y_test)) < 2:
                X_plot, y_plot = X, y
            else:
                X_plot, y_plot = X_test, y_test
            
            if len(np.unique(y_plot)) < 2:
                ax.text(0.5, 0.5, "⚠️ Insufficient class diversity for ROC analysis\nUsing demonstration data", 
                       ha='center', va='center', fontsize=14, 
                       bbox=dict(boxstyle="round,pad=0.5", facecolor=colors['warning'], alpha=0.7))
                ax.set_axis_off()
            else:
                # Plot ROC curves
                for (name, model), color in zip(models.items(), model_colors):
                    try:
                        model.fit(X_train, y_train)
                        y_pred_proba = model.predict_proba(X_plot)[:, 1]
                        fpr, tpr, _ = roc_curve(y_plot, y_pred_proba)
                        auc_score = roc_auc_score(y_plot, y_pred_proba)
                        
                        ax.plot(fpr, tpr, label=f'{name} (AUC = {auc_score:.3f})', 
                               color=color, linewidth=2.5, alpha=0.8)
                    except Exception as e:
                        print(f"Error with {name}: {e}")
                
                # Enhanced styling
                ax.plot([0, 1], [0, 1], 'k--', alpha=0.5, linewidth=1.5, label='Random Classifier')
                ax.set_xlabel('False Positive Rate', fontsize=12, fontweight='bold')
                ax.set_ylabel('True Positive Rate', fontsize=12, fontweight='bold')
                ax.set_title('ROC Curves - Cardiovascular Risk Prediction Models', 
                           fontsize=14, fontweight='bold', pad=20)
                ax.legend(loc='lower right', frameon=True, fancybox=True, shadow=True)
                ax.grid(True, alpha=0.3)
                ax.set_facecolor('#fafbfc')
                
        except Exception as e:
            ax.text(0.5, 0.5, f"⚠️ Analysis Error:\n{str(e)}", ha='center', va='center',
                   fontsize=12, bbox=dict(boxstyle="round,pad=0.5", facecolor=colors['danger'], alpha=0.7))
            ax.set_axis_off()
        
        # Embed plot
        canvas = FigureCanvasTkAgg(fig, plot_area)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
        
        plt.tight_layout()

    def create_accuracy_plot(self, parent, colors):
        """Create enhanced accuracy comparison"""
        acc_frame = tk.Frame(parent, bg=colors['white'])
        self.plot_frames["acc"] = acc_frame
        
        # Plot container
        plot_container = tk.Frame(acc_frame, bg=colors['white'], relief='solid', bd=2)
        plot_container.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Header
        header = tk.Frame(plot_container, bg=colors['success'], height=50)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        title_label = tk.Label(header, text="🎯 Model Performance Metrics - Accuracy & Precision Analysis", 
                             font=("Georgia", 16, "bold"), 
                             fg=colors['white'], bg=colors['success'])
        title_label.pack(expand=True, pady=15)
        
        # Plot area
        plot_area = tk.Frame(plot_container, bg=colors['white'])
        plot_area.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Create enhanced accuracy plot
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        fig.patch.set_facecolor('white')
        
        try:
            from sklearn.linear_model import LogisticRegression
            from sklearn.tree import DecisionTreeClassifier
            from sklearn.neighbors import KNeighborsClassifier
            from sklearn.metrics import precision_score, recall_score, f1_score
            
            df = load_heart_data()
            df = df[pd.to_numeric(df['age'], errors='coerce').notnull()]
            X = df.drop('target', axis=1)
            y = df['target'].astype(int)  # <-- Convert to int
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            models = {
                'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
                'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
                'Decision Tree': DecisionTreeClassifier(random_state=42, max_depth=10),
                'K-Neighbors': KNeighborsClassifier(n_neighbors=5)
            }
            
            # Calculate metrics
            metrics_data = {'Model': [], 'Accuracy': [], 'Precision': [], 'Recall': [], 'F1-Score': []}
            
            for name, model in models.items():
                try:
                    model.fit(X_train, y_train)
                    y_pred = model.predict(X_test)
                    
                    # Handle edge cases for metrics calculation
                    if len(np.unique(y_test)) < 2:
                        # If only one class in test set, use training set for metrics
                        y_pred_train = model.predict(X_train)
                        metrics_data['Model'].append(name)
                        metrics_data['Accuracy'].append(model.score(X_train, y_train))
                        metrics_data['Precision'].append(precision_score(y_train, y_pred_train, average='weighted', zero_division=0))
                        metrics_data['Recall'].append(recall_score(y_train, y_pred_train, average='weighted', zero_division=0))
                        metrics_data['F1-Score'].append(f1_score(y_train, y_pred_train, average='weighted', zero_division=0))
                    else:
                        metrics_data['Model'].append(name)
                        metrics_data['Accuracy'].append(model.score(X_test, y_test))
                        metrics_data['Precision'].append(precision_score(y_test, y_pred, average='weighted', zero_division=0))
                        metrics_data['Recall'].append(recall_score(y_test, y_pred, average='weighted', zero_division=0))
                        metrics_data['F1-Score'].append(f1_score(y_test, y_pred, average='weighted', zero_division=0))
                except Exception as e:
                    print(f"Error with model {name}: {e}")
                    # Add default values if model fails
                    metrics_data['Model'].append(name)
                    metrics_data['Accuracy'].append(0.0)
                    metrics_data['Precision'].append(0.0)
                    metrics_data['Recall'].append(0.0)
                    metrics_data['F1-Score'].append(0.0)
            
            # Accuracy bar chart
            model_colors = [colors['chart_blue'], colors['chart_red'], colors['chart_green'], colors['chart_orange']]
            bars1 = ax1.bar(metrics_data['Model'], metrics_data['Accuracy'], 
                           color=model_colors, alpha=0.8, edgecolor='white', linewidth=2)
            
            ax1.set_ylabel('Accuracy Score', fontweight='bold')
            ax1.set_title('Model Accuracy Comparison', fontweight='bold', pad=15)
            ax1.set_ylim(0, 1.1)
            ax1.grid(True, alpha=0.3, axis='y')
            ax1.set_facecolor('#fafbfc')
            
            # Add value labels on bars
            for bar, acc in zip(bars1, metrics_data['Accuracy']):
                height = bar.get_height()
                ax1.text(bar.get_x() + bar.get_width()/2., height + 0.02, 
                        f'{acc:.3f}', ha='center', va='bottom', fontweight='bold')
            
            # Comprehensive metrics comparison
            x_pos = np.arange(len(metrics_data['Model']))
            width = 0.2
            
            bars2 = ax2.bar(x_pos - width*1.5, metrics_data['Precision'], width, 
                           label='Precision', color=colors['chart_green'], alpha=0.8)
            bars3 = ax2.bar(x_pos - width*0.5, metrics_data['Recall'], width, 
                           label='Recall', color=colors['chart_orange'], alpha=0.8)  
            bars4 = ax2.bar(x_pos + width*0.5, metrics_data['F1-Score'], width, 
                           label='F1-Score', color=colors['chart_purple'], alpha=0.8)
            bars5 = ax2.bar(x_pos + width*1.5, metrics_data['Accuracy'], width, 
                           label='Accuracy', color=colors['chart_blue'], alpha=0.8)
            
            ax2.set_ylabel('Score', fontweight='bold')
            ax2.set_title('Comprehensive Performance Metrics', fontweight='bold', pad=15)
            ax2.set_xticks(x_pos)
            ax2.set_xticklabels(metrics_data['Model'], rotation=45, ha='right')
            ax2.legend(frameon=True, fancybox=True, shadow=True)
            ax2.set_ylim(0, 1.1)
            ax2.grid(True, alpha=0.3, axis='y')
            ax2.set_facecolor('#fafbfc')
            
        except Exception as e:
            ax1.text(0.5, 0.5, f"⚠️ Metrics Error:\n{str(e)}", ha='center', va='center',
                    fontsize=12, bbox=dict(boxstyle="round,pad=0.5", facecolor=colors['danger'], alpha=0.7))
            ax1.set_axis_off()
            ax2.set_axis_off()
        
        # Embed plot
        canvas = FigureCanvasTkAgg(fig, plot_area)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
        
        plt.tight_layout()

    def create_correlation_plot(self, parent, colors):
        """Create enhanced correlation heatmap"""
        corr_frame = tk.Frame(parent, bg=colors['white'])
        self.plot_frames["corr"] = corr_frame
        
        # Plot container
        plot_container = tk.Frame(corr_frame, bg=colors['white'], relief='solid', bd=2)
        plot_container.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Header
        header = tk.Frame(plot_container, bg=colors['warning'], height=50)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        title_label = tk.Label(header, text="🔗 Feature Correlation Matrix - Data Relationships Analysis", 
                             font=("Georgia", 16, "bold"), 
                             fg=colors['white'], bg=colors['warning'])
        title_label.pack(expand=True, pady=15)
        
        # Plot area
        plot_area = tk.Frame(plot_container, bg=colors['white'])
        plot_area.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Create enhanced correlation plot
        fig, ax = plt.subplots(figsize=(12, 10))
        fig.patch.set_facecolor('white')
        
        try:
            import seaborn as sns
            
            df = load_heart_data()
            df = df[pd.to_numeric(df['age'], errors='coerce').notnull()]
            
            # Ensure all columns are numeric
            for col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
            
            # Remove any rows with NaN values
            df = df.dropna()
            
            # Calculate correlation matrix
            corr_matrix = df.corr()
            
            # Create mask for upper triangle
            mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
            
            # Enhanced heatmap
            sns.heatmap(corr_matrix, 
                       mask=mask,
                       annot=True, 
                       cmap='RdYlBu_r', 
                       center=0, 
                       square=True, 
                       ax=ax, 
                       fmt='.2f',
                       cbar_kws={"shrink": .8, "label": "Correlation Coefficient"},
                       annot_kws={"size": 9, "weight": "bold"})
            
            ax.set_title('Medical Feature Correlation Heatmap\nCardiovascular Risk Factors', 
                        fontsize=16, fontweight='bold', pad=25)
            
            # Customize appearance
            ax.set_facecolor('#fafbfc')
            
            # Rotate labels for better readability
            plt.setp(ax.get_xticklabels(), rotation=45, ha='right', fontweight='bold')
            plt.setp(ax.get_yticklabels(), rotation=0, fontweight='bold')
            
        except Exception as e:
            ax.text(0.5, 0.5, f"⚠️ Correlation Analysis Error:\n{str(e)}", ha='center', va='center',
                   fontsize=12, bbox=dict(boxstyle="round,pad=0.5", facecolor=colors['danger'], alpha=0.7))
            ax.set_axis_off()
        
        # Embed plot
        canvas = FigureCanvasTkAgg(fig, plot_area)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
        
        plt.tight_layout()

    def create_action_buttons(self, parent, colors):
        """Create enhanced action buttons"""
        action_frame = tk.Frame(parent, bg=colors['light'], height=120)
        action_frame.pack(fill="x", side="top")
        action_frame.pack_propagate(False)

        button_container = tk.Frame(action_frame, bg=colors['light'])
        button_container.pack(expand=True, pady=40)

        def create_action_button(text, command, bg_color, icon=""):
            btn_frame = tk.Frame(button_container, bg=bg_color, relief='flat')
            btn_frame.pack(side="left", padx=22)  # <-- Change to side="left"

            btn = tk.Button(btn_frame, text=f"{icon} {text}", command=command,
                            font=("Georgia", 18, "bold"),
                            bg=bg_color, fg=colors['white'],
                            activebackground=self.darken_color(bg_color),
                            activeforeground=colors['white'],
                            relief='flat', bd=0, cursor="hand2",
                            padx=50, pady=25)
            btn.pack(padx=12, pady=12)

            def on_enter(e):
                btn.config(bg=self.darken_color(bg_color))
            def on_leave(e):
                btn.config(bg=bg_color)

            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)

            return btn

        self.export_btn = create_action_button("Export Analytics", self.export_analytics,
                                              colors['success'], "💾")
        self.refresh_btn = create_action_button("Refresh Data", self.refresh_analytics,
                                               colors['info'], "🔄")
        self.back_btn = create_action_button("Dashboard", self.back_to_dashboard,
                                             colors['danger'], "🏠")

    def create_status_bar(self, parent, colors):
        """Create professional status bar"""
        status_frame = tk.Frame(parent, bg=colors['primary'], height=45)
        status_frame.pack(fill="x", side="bottom")  # <-- This is correct
        status_frame.pack_propagate(False)
        
        # Status message
        self.status_var.set("📊 Analytics Dashboard Ready • Interactive Medical Data Visualization")
        
        status_label = tk.Label(status_frame, textvariable=self.status_var,
                              font=("Georgia", 11, "bold"), fg=colors['white'],
                              bg=colors['primary'], anchor="w")
        status_label.pack(side="left", padx=25, pady=12)
        
        # Current view indicator
        self.view_var = tk.StringVar()
        self.view_var.set("Current: ROC Analysis")
        
        view_label = tk.Label(status_frame, textvariable=self.view_var,
                            font=("Georgia", 11), fg=colors['light'],
                            bg=colors['primary'], anchor="e")
        view_label.pack(side="right", padx=25, pady=12)

    def darken_color(self, color):
        """Utility function to darken colors for hover effects"""
        color_map = {
            '#27ae60': '#219a52',  # success
            '#e74c3c': '#c0392b',  # danger  
            '#17a2b8': '#138496',  # info
            '#3498db': '#2980b9',  # primary
            '#f39c12': '#e67e22'   # warning
        }
        return color_map.get(color, color)

    def export_analytics(self):
        """Export current analytics data"""
        try:
            from tkinter import filedialog, messagebox
            
            filename = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("PDF files", "*.pdf"), ("All files", "*.*")],
                title="💾 Export Current Analytics View",
                initialfilename=f"medical_analytics_{self.current_plot or 'dashboard'}"
            )
            
            if filename:
                # Get current plot figure
                current_frame = self.plot_frames.get(self.current_plot or 'roc')
                if current_frame:
                    # Find canvas in current frame and save
                    for widget in current_frame.winfo_children():
                        if hasattr(widget, 'winfo_children'):
                            for child in widget.winfo_children():
                                if hasattr(child, 'winfo_children'):
                                    for grandchild in child.winfo_children():
                                        if isinstance(grandchild, FigureCanvasTkAgg):
                                            grandchild.figure.savefig(filename, dpi=300, bbox_inches='tight', 
                                                                    facecolor='white', edgecolor='none')
                                            break
                
                self.status_var.set(f"✅ Analytics exported successfully to {os.path.basename(filename)}")
                messagebox.showinfo("Export Successful", 
                                  f"📊 Analytics view has been exported!\n\n"
                                  f"File: {os.path.basename(filename)}\n"
                                  f"Location: {os.path.dirname(filename)}")
                
        except Exception as e:
            self.status_var.set("❌ Export failed")
            messagebox.showerror("Export Error", 
                               f"❌ Failed to export analytics:\n\n{str(e)}")

    def refresh_analytics(self):
        """Refresh analytics data and plots"""
        try:
            self.status_var.set("🔄 Refreshing analytics data...")
            self.window.update()
            
            # Clear existing plots
            for frame in self.plot_frames.values():
                for widget in frame.winfo_children():
                    widget.destroy()
            
            # Recreate plots with fresh data
            colors = {
                'primary': '#2c3e50', 'secondary': '#34495e', 'accent': '#3498db',
                'success': '#27ae60', 'warning': '#f39c12', 'danger': '#e74c3c',
                'info': '#17a2b8', 'light': '#ecf0f1', 'white': '#ffffff',
                'text_dark': '#2c3e50', 'text_light': '#7f8c8d',
                'chart_blue': '#3498db', 'chart_red': '#e74c3c', 
                'chart_green': '#27ae60', 'chart_orange': '#f39c12', 'chart_purple': '#9b59b6'
            }
            
            self.create_roc_plot(self.window.winfo_children()[0].winfo_children()[0].winfo_children()[0], colors)
            self.create_accuracy_plot(self.window.winfo_children()[0].winfo_children()[0].winfo_children()[0], colors)
            self.create_correlation_plot(self.window.winfo_children()[0].winfo_children()[0].winfo_children()[0], colors)
            
            # Show current plot
            if self.current_plot and self.current_plot in self.plot_frames:
                self.plot_frames[self.current_plot].pack(fill="both", expand=True, padx=20, pady=10)
            
            self.status_var.set("✅ Analytics data refreshed successfully")
            
        except Exception as e:
            self.status_var.set("❌ Refresh failed")
            messagebox.showerror("Refresh Error", 
                               f"❌ Failed to refresh analytics:\n\n{str(e)}")

    def back_to_dashboard(self):
        """Enhanced navigation back to dashboard"""
        try:
            self.status_var.set("🏠 Returning to medical dashboard...")
            self.window.update()
            
            # Destroy current window
            self.window.destroy()
            
            # Show dashboard
            if hasattr(self.app, 'current_user') and self.app.current_user:
                self.app.show_dashboard(self.app.current_user)
            else:
                # Fallback to welcome screen if no current user
                self.app.show_welcome()
                
        except Exception as e:
            print(f"Navigation error: {e}")
            # Fallback - destroy window and show welcome
            try:
                self.window.destroy()
            except:
                pass
            self.app.show_welcome()