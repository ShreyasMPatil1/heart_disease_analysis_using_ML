import tkinter as tk
from tkinter import messagebox
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../backend'))
from predictor import predictor
from history_manager import history_manager
import os
from assets.theme import get_theme, set_theme
from PIL import Image, ImageTk
from tkinter import filedialog
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter.font as tkFont

FEATURES = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal']

class PredictionResultWindow:
    def __init__(self, parent, app, username, inputs):
        self.parent = parent  # Tkinter parent (root)
        self.app = app        # App instance for navigation
        self.username = username
        self.inputs = inputs
        self.theme = get_theme()
        self.window = tk.Toplevel(parent)
        self.window.configure(bg='#f8f9fa')
        self.window.title("Heart Disease Prediction - Result")
        self.window.geometry("800x700")
        self.window.resizable(True, True)
        self.window.state('zoomed')
        self.is_fullscreen = False
        self.window.lift()
        self.window.focus_force()
        
        self.setup_fonts()
        
        # Set custom window icon (optional - skip if causing issues)
        try:
            icon_path = os.path.join(os.path.dirname(__file__), self.theme['icon'])
            self.window.iconbitmap(icon_path)
        except Exception as e:
            pass  # Ignore if icon file is missing or invalid

        # Get prediction
        try:
            self.results = predictor.predict(inputs)
            # Save to history if not guest (use highest confidence as main)
            if username != "Guest":
                # Find highest confidence result
                highest_confidence = 0
                highest_confidence_result = None
                for alg, res in self.results.items():
                    if res['probability'] > highest_confidence:
                        highest_confidence = res['probability']
                        highest_confidence_result = res
                
                # Use highest confidence result or fallback to ensemble
                if highest_confidence_result:
                    main_pred = highest_confidence_result['prediction']
                    main_prob = highest_confidence_result['probability']
                else:
                    main_pred = self.results.get('Ensemble', self.results['RandomForest'])['prediction']
                    main_prob = self.results.get('Ensemble', self.results['RandomForest'])['probability']
                
                history_manager.add_record(username, inputs, main_pred, main_prob)
        except Exception as e:
            print(f"[ERROR] Prediction failed: {str(e)}")
            import traceback
            traceback.print_exc()
            messagebox.showerror("Error", f"Prediction failed: {str(e)}")
            self.window.destroy()
            return
            
        self.window.protocol("WM_DELETE_WINDOW", self.on_close)
        self.window.bind('<F11>', self.toggle_fullscreen)
        self.window.bind('<Escape>', self.exit_fullscreen)
        
        try:
            print("[DEBUG] Creating widgets...")
            self.create_widgets()
            print("[DEBUG] Widgets created successfully")
        except Exception as e:
            print(f"[ERROR] Error creating widgets: {e}")
            import traceback
            traceback.print_exc()

    def setup_fonts(self):
        """Setup elegant fonts"""
        self.title_font = tkFont.Font(family="Georgia", size=32, weight="bold")
        self.subtitle_font = tkFont.Font(family="Segoe UI", size=16)
        self.result_font = tkFont.Font(family="Georgia", size=24, weight="bold")
        self.table_header_font = tkFont.Font(family="Segoe UI", size=14, weight="bold")
        self.table_font = tkFont.Font(family="Segoe UI", size=12)
        self.button_font = tkFont.Font(family="Segoe UI", size=12, weight="bold")
        self.tip_font = tkFont.Font(family="Segoe UI", size=11)

    def reload_theme(self):
        self.theme = get_theme()
        self.window.configure(bg='#f8f9fa')
        for widget in self.window.winfo_children():
            widget.destroy()
        self.setup_fonts()
        self.create_widgets()

    def toggle_fullscreen(self, event=None):
        self.is_fullscreen = not self.is_fullscreen
        self.window.attributes("-fullscreen", self.is_fullscreen)

    def exit_fullscreen(self, event=None):
        self.is_fullscreen = False
        self.window.attributes("-fullscreen", False)
        
    def create_widgets(self):
        theme = self.theme
        
        # Main container
        main_container = tk.Frame(self.window, bg='#f8f9fa')
        main_container.pack(fill="both", expand=True)
        
        # Header
        self.create_header(main_container)
        
        # Scrollable content
        self.create_scrollable_content(main_container)
        
        # Footer with actions
        self.create_footer(main_container)

    def create_header(self, parent):
        """Create elegant header with result overview"""
        header_frame = tk.Frame(parent, bg='#2c3e50', height=140)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        header_content = tk.Frame(header_frame, bg='#2c3e50')
        header_content.pack(fill="both", expand=True, padx=40, pady=25)
        
        # Back button
        back_btn = tk.Button(header_content, text="← Back", command=self.back_to_dashboard,
                            font=('Segoe UI', 12, 'bold'), bg='#34495e', fg='white',
                            activebackground='#4a6741', activeforeground='white',
                            relief='flat', bd=0, cursor='hand2', padx=15, pady=8)
        back_btn.pack(side="left", anchor="n")
        
        self.add_button_hover_effect(back_btn, '#34495e', '#4a6741')
        
        # Center content
        center_frame = tk.Frame(header_content, bg='#2c3e50')
        center_frame.pack(expand=True)
        
        # Title
        title_label = tk.Label(center_frame, text="Risk Assessment Complete", 
                              font=self.title_font, fg='white', bg='#2c3e50')
        title_label.pack()
        
        # Get main prediction result (highest confidence)
        highest_confidence = 0
        highest_confidence_alg = None
        highest_confidence_result = None
        
        for alg, res in self.results.items():
            if res['probability'] > highest_confidence:
                highest_confidence = res['probability']
                highest_confidence_alg = alg
                highest_confidence_result = res
        
        # Use highest confidence result as main result
        if highest_confidence_result:
            main_pred = highest_confidence_result['prediction']
            main_prob = highest_confidence_result['probability']
        else:
            # Fallback to ensemble if no highest confidence found
            main_pred = self.results.get('Ensemble', self.results['RandomForest'])['prediction']
            main_prob = self.results.get('Ensemble', self.results['RandomForest'])['probability']
            highest_confidence_alg = 'Ensemble'
        
        # Calculate medical risk score
        medical_risk_score = predictor.calculate_medical_risk_score(self.inputs) if hasattr(predictor, 'calculate_medical_risk_score') else None
        
        # Result indicator
        result_frame = tk.Frame(center_frame, bg='#2c3e50')
        result_frame.pack(pady=(15, 0))
        
        if main_pred == 1:
            risk_text = "HIGH RISK"
            risk_color = "#e74c3c"
            risk_icon = "⚠"
        else:
            risk_text = "LOW RISK"
            risk_color = "#27ae60"
            risk_icon = "✓"
        
        # Risk indicator with elegant styling
        risk_indicator = tk.Frame(result_frame, bg=risk_color, relief='flat', bd=0)
        risk_indicator.pack(ipadx=30, ipady=15)
        
        indicator_content = tk.Frame(risk_indicator, bg=risk_color)
        indicator_content.pack()
        
        icon_label = tk.Label(indicator_content, text=risk_icon, font=('Segoe UI', 20), 
                             fg='white', bg=risk_color)
        icon_label.pack(side="left", padx=(0, 10))
        
        risk_label = tk.Label(indicator_content, text=risk_text, 
                             font=self.result_font, fg='white', bg=risk_color)
        risk_label.pack(side="left")
        
        # Add "MOST CONFIDENT RESULT" label
        final_label = tk.Label(center_frame, text=f"🏆 MOST CONFIDENT RESULT ({highest_confidence_alg})", 
                              font=('Segoe UI', 12, 'bold'), fg='#ecf0f1', bg='#2c3e50')
        final_label.pack(pady=(5, 0))
        
        # Confidence
        conf_text = f"Confidence: {main_prob:.1%}"
        if medical_risk_score is not None:
            conf_text += f" | Medical Risk Score: {medical_risk_score}"
        conf_label = tk.Label(center_frame, text=conf_text, 
                             font=self.subtitle_font, fg='#bdc3c7', bg='#2c3e50')
        conf_label.pack(pady=(10, 0))

    def create_scrollable_content(self, parent):
        """Create scrollable content area"""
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
        
        # Content sections
        content_container = tk.Frame(scrollable_frame, bg='#f8f9fa')
        content_container.pack(fill="both", expand=True, padx=40, pady=30)
        
        # Model comparison section
        self.create_model_comparison(content_container)
        
        # Risk visualization
        self.create_risk_visualization(content_container)
        
        # Health recommendations
        self.create_health_recommendations(content_container)
        
        # Bind mousewheel to canvas
        self.canvas = canvas  # Keep reference to canvas
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)
        self.window.protocol("WM_DELETE_WINDOW", self.on_close)

    def on_mousewheel(self, event):
        try:
            self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        except tk.TclError:
            pass  # Canvas no longer exists

    def on_close(self):
        # Unbind mousewheel event before destroying window
        self.canvas.unbind_all("<MouseWheel>")
        self.window.destroy()

    def create_model_comparison(self, parent):
        """Create elegant model comparison table"""
        section_frame = tk.Frame(parent, bg='white', relief='flat', bd=0)
        section_frame.pack(fill="x", pady=(0, 30))
        
        # Add shadow
        shadow_frame = tk.Frame(parent, bg='#dee2e6', height=3, relief='flat', bd=0)
        shadow_frame.pack(fill="x", pady=(0, 27))
        shadow_frame.lower()
        
        content_frame = tk.Frame(section_frame, bg='white')
        content_frame.pack(fill="both", expand=True, padx=30, pady=25)
        
        # Section title
        title_label = tk.Label(content_frame, text="📊 Algorithm Comparison", 
                              font=('Segoe UI', 20, 'bold'), fg='#2c3e50', bg='white', anchor='w')
        title_label.pack(fill="x", pady=(0, 20))
        
        # Find the result with highest confidence
        highest_confidence = 0
        highest_confidence_alg = None
        for alg, res in self.results.items():
            if res['probability'] > highest_confidence:
                highest_confidence = res['probability']
                highest_confidence_alg = alg
        
        # Add explanation text
        explanation_text = f"Individual algorithms provide insights. The MOST CONFIDENT result ({highest_confidence_alg}) is highlighted below."
        explanation_label = tk.Label(content_frame, text=explanation_text, 
                                   font=('Segoe UI', 12), fg='#7f8c8d', bg='white', anchor='w')
        explanation_label.pack(fill="x", pady=(0, 15))
        
        # Table container
        table_container = tk.Frame(content_frame, bg='white')
        table_container.pack(fill="x")
        
        # Table header
        header_frame = tk.Frame(table_container, bg='#34495e', height=50)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        headers = ["Algorithm", "Prediction", "Confidence", "Status"]
        header_widths = [0.25, 0.25, 0.25, 0.25]
        
        for i, (header, width) in enumerate(zip(headers, header_widths)):
            header_label = tk.Label(header_frame, text=header, font=self.table_header_font,
                                   bg='#34495e', fg='white', anchor='center')
            header_label.place(relx=sum(header_widths[:i]), rely=0, relwidth=width, relheight=1)
        
        # Table rows
        row_colors = ['#ecf0f1', 'white']
        for i, (alg, res) in enumerate(self.results.items()):
            # Check if this is the highest confidence result
            is_highest_confidence = alg == highest_confidence_alg
            
            # Use special styling for highest confidence result
            if is_highest_confidence:
                row_bg = '#3498db'  # Blue background for highest confidence
                text_color = 'white'
                border_color = '#2980b9'
            else:
                row_bg = row_colors[i % 2]
                text_color = '#2c3e50'
                border_color = row_bg
            
            row_frame = tk.Frame(table_container, bg=border_color, height=45)
            row_frame.pack(fill="x")
            row_frame.pack_propagate(False)
            
            # Inner frame for content
            inner_frame = tk.Frame(row_frame, bg=row_bg, height=43)
            inner_frame.pack(fill="both", expand=True, padx=1, pady=1)
            inner_frame.pack_propagate(False)
            
            # Algorithm name
            alg_text = f"🏆 {alg}" if is_highest_confidence else alg
            alg_label = tk.Label(inner_frame, text=alg_text, font=self.table_font,
                                bg=row_bg, fg=text_color, anchor='center')
            alg_label.place(relx=0, rely=0, relwidth=0.25, relheight=1)
            
            # Prediction
            pred_text = "HIGH RISK" if res['prediction'] == 1 else "LOW RISK"
            if is_highest_confidence:
                pred_color = "#ffffff"  # White text for highest confidence
            else:
                pred_color = "#e74c3c" if res['prediction'] == 1 else "#27ae60"
            pred_label = tk.Label(inner_frame, text=pred_text, font=self.table_font,
                                 bg=row_bg, fg=pred_color, anchor='center')
            pred_label.place(relx=0.25, rely=0, relwidth=0.25, relheight=1)
            
            # Confidence
            conf_label = tk.Label(inner_frame, text=f"{res['probability']:.1%}", font=self.table_font,
                                 bg=row_bg, fg=text_color, anchor='center')
            conf_label.place(relx=0.5, rely=0, relwidth=0.25, relheight=1)
            
            # Status indicator
            if is_highest_confidence:
                status_icon = "⭐"  # Star for highest confidence
            else:
                status_icon = "🔴" if res['prediction'] == 1 else "🟢"
            status_label = tk.Label(inner_frame, text=status_icon, font=('Segoe UI', 16),
                                   bg=row_bg, fg=text_color, anchor='center')
            status_label.place(relx=0.75, rely=0, relwidth=0.25, relheight=1)
        
        # Add highest confidence result summary
        if highest_confidence_alg:
            highest_result = self.results[highest_confidence_alg]
            highest_pred = "HIGH RISK" if highest_result['prediction'] == 1 else "LOW RISK"
            highest_conf = highest_result['probability']
            
            summary_frame = tk.Frame(content_frame, bg='#f8f9fa', relief='flat', bd=1)
            summary_frame.pack(fill="x", pady=(20, 0))
            
            summary_text = f"🏆 MOST CONFIDENT RESULT: {highest_confidence_alg} - {highest_pred} (Confidence: {highest_conf:.1%})"
            summary_label = tk.Label(summary_frame, text=summary_text, 
                                   font=('Segoe UI', 14, 'bold'), fg='#2c3e50', bg='#f8f9fa')
            summary_label.pack(pady=15)

    def create_risk_visualization(self, parent):
        """Create risk visualization chart"""
        section_frame = tk.Frame(parent, bg='white', relief='flat', bd=0)
        section_frame.pack(fill="x", pady=(0, 30))
        
        # Add shadow
        shadow_frame = tk.Frame(parent, bg='#dee2e6', height=3, relief='flat', bd=0)
        shadow_frame.pack(fill="x", pady=(0, 27))
        shadow_frame.lower()
        
        content_frame = tk.Frame(section_frame, bg='white')
        content_frame.pack(fill="both", expand=True, padx=30, pady=25)
        
        # Section title
        title_label = tk.Label(content_frame, text="📈 Risk Probability Visualization", 
                              font=('Segoe UI', 20, 'bold'), fg='#2c3e50', bg='white', anchor='w')
        title_label.pack(fill="x", pady=(0, 20))
        
        # Create matplotlib chart
        try:
            # Find highest confidence result for visualization
            highest_confidence = 0
            highest_confidence_result = None
            for alg, res in self.results.items():
                if res['probability'] > highest_confidence:
                    highest_confidence = res['probability']
                    highest_confidence_result = res
            
            # Use highest confidence result or fallback to ensemble
            if highest_confidence_result:
                main_prob = highest_confidence_result['probability']
            else:
                main_prob = self.results.get('Ensemble', self.results['RandomForest'])['probability']
            
            fig = Figure(figsize=(10, 4), dpi=100, facecolor='white')
            ax = fig.add_subplot(111)
            
            # Create risk meter
            categories = ['Low Risk\n(0-30%)', 'Moderate Risk\n(30-70%)', 'High Risk\n(70-100%)']
            colors = ['#27ae60', '#f39c12', '#e74c3c']
            ranges = [(0, 0.3), (0.3, 0.7), (0.7, 1.0)]
            
            # Draw risk zones
            for i, (start, end) in enumerate(ranges):
                ax.barh(0, end-start, left=start, color=colors[i], alpha=0.3, height=0.3)
                ax.text((start+end)/2, 0.2, categories[i], ha='center', va='center', 
                       fontsize=10, weight='bold')
            
            # Draw risk indicator
            ax.barh(0, main_prob, color='#2c3e50', height=0.1, alpha=0.8)
            ax.plot([main_prob], [0], marker='v', markersize=15, color='#2c3e50')
            ax.text(main_prob, -0.15, f'{main_prob:.1%}', ha='center', va='top', 
                   fontsize=12, weight='bold')
            
            ax.set_xlim(0, 1)
            ax.set_ylim(-0.3, 0.5)
            ax.set_xlabel('Risk Probability', fontsize=12, fontweight='bold')
            ax.set_title('Your Heart Disease Risk Assessment', fontsize=14, fontweight='bold', pad=20)
            ax.set_yticks([])
            ax.grid(True, axis='x', alpha=0.3)
            
            # Remove top and right spines
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.spines['left'].set_visible(False)
            
            fig.tight_layout()
            
            # Embed in tkinter
            chart_frame = tk.Frame(content_frame, bg='white')
            chart_frame.pack(fill="x", pady=10)
            
            canvas = FigureCanvasTkAgg(fig, master=chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
            
        except Exception as e:
            print(f"[WARNING] Could not create risk visualization: {e}")
            # Fallback to simple text indicator
            fallback_frame = tk.Frame(content_frame, bg='#ecf0f1', height=100)
            fallback_frame.pack(fill="x", pady=10)
            fallback_frame.pack_propagate(False)
            
            risk_text = f"Risk Level: {main_prob:.1%}"
            risk_label = tk.Label(fallback_frame, text=risk_text, 
                                 font=('Segoe UI', 18, 'bold'), 
                                 fg='#2c3e50', bg='#ecf0f1')
            risk_label.pack(expand=True)

    def create_health_recommendations(self, parent):
        """Create health recommendations section"""
        section_frame = tk.Frame(parent, bg='white', relief='flat', bd=0)
        section_frame.pack(fill="x", pady=(0, 30))
        
        # Add shadow
        shadow_frame = tk.Frame(parent, bg='#dee2e6', height=3, relief='flat', bd=0)
        shadow_frame.pack(fill="x", pady=(0, 27))
        shadow_frame.lower()
        
        content_frame = tk.Frame(section_frame, bg='white')
        content_frame.pack(fill="both", expand=True, padx=30, pady=25)
        
        # Section title
        main_pred = self.results.get('Ensemble', self.results['RandomForest'])['prediction']
        title_icon = "🚨" if main_pred == 1 else "💚"
        title_text = f"{title_icon} Health Recommendations"
        
        title_label = tk.Label(content_frame, text=title_text, 
                              font=('Segoe UI', 20, 'bold'), fg='#2c3e50', bg='white', anchor='w')
        title_label.pack(fill="x", pady=(0, 20))
        
        # Recommendations based on risk level
        if main_pred == 1:
            recommendations = [
                ("🏥", "Immediate Medical Attention", "Consult a cardiologist immediately for comprehensive evaluation"),
                ("📊", "Regular Monitoring", "Monitor blood pressure, cholesterol, and heart rate regularly"),
                ("🥗", "Heart-Healthy Diet", "Follow a low-sodium, low-cholesterol diet rich in fruits and vegetables"),
                ("💊", "Medication Compliance", "Take prescribed medications exactly as directed by your physician"),
                ("🚫", "Lifestyle Changes", "Quit smoking immediately and limit alcohol consumption"),
                ("🏃‍♂️", "Safe Exercise", "Exercise only under medical supervision and as approved by your doctor")
            ]
            rec_color = "#e74c3c"
        else:
            recommendations = [
                ("💪", "Maintain Healthy Lifestyle", "Continue your current healthy habits and regular exercise routine"),
                ("🍎", "Balanced Nutrition", "Maintain a balanced diet with plenty of fruits, vegetables, and whole grains"),
                ("🏃‍♀️", "Regular Exercise", "Aim for at least 150 minutes of moderate exercise per week"),
                ("🩺", "Preventive Care", "Schedule annual health check-ups and screenings"),
                ("😴", "Quality Sleep", "Ensure 7-9 hours of quality sleep each night"),
                ("🧘‍♂️", "Stress Management", "Practice stress reduction techniques like meditation or yoga")
            ]
            rec_color = "#27ae60"
        
        # Create recommendation cards
        for i, (icon, title, description) in enumerate(recommendations):
            self.create_recommendation_card(content_frame, icon, title, description, rec_color, i)

    def create_recommendation_card(self, parent, icon, title, description, color, index):
        """Create individual recommendation card"""
        card_frame = tk.Frame(parent, bg='#f8f9fa', relief='flat', bd=0)
        card_frame.pack(fill="x", pady=(0, 15))
        
        card_content = tk.Frame(card_frame, bg='#f8f9fa')
        card_content.pack(fill="both", expand=True, padx=20, pady=15)
        
        # Icon and content layout
        icon_frame = tk.Frame(card_content, bg=color, width=50, height=50)
        icon_frame.pack(side="left", anchor="n")
        icon_frame.pack_propagate(False)
        
        icon_label = tk.Label(icon_frame, text=icon, font=('Segoe UI', 20), 
                             fg='white', bg=color)
        icon_label.place(relx=0.5, rely=0.5, anchor='center')
        
        # Text content
        text_frame = tk.Frame(card_content, bg='#f8f9fa')
        text_frame.pack(side="left", fill="both", expand=True, padx=(15, 0))
        
        title_label = tk.Label(text_frame, text=title, font=('Segoe UI', 14, 'bold'),
                              fg='#2c3e50', bg='#f8f9fa', anchor='w')
        title_label.pack(fill="x")
        
        desc_label = tk.Label(text_frame, text=description, font=self.tip_font,
                             fg='#7f8c8d', bg='#f8f9fa', anchor='w', wraplength=500, justify='left')
        desc_label.pack(fill="x", pady=(5, 0))

    def create_footer(self, parent):
        """Create footer with action buttons"""
        footer_frame = tk.Frame(parent, bg='#34495e', height=80)
        footer_frame.pack(fill="x", side="bottom")
        footer_frame.pack_propagate(False)
        
        footer_content = tk.Frame(footer_frame, bg='#34495e')
        footer_content.pack(expand=True, fill="both", padx=40, pady=20)
        
        # Left side - Patient info
        info_text = f"Assessment for: {self.username} | Date: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}"
        info_label = tk.Label(footer_content, text=info_text, 
                             font=('Segoe UI', 11), fg='#bdc3c7', bg='#34495e')
        info_label.pack(side="left")
        
        # Right side - Action buttons
        button_frame = tk.Frame(footer_content, bg='#34495e')
        button_frame.pack(side="right")
        
        # Download report button
        download_btn = tk.Button(button_frame, text="📄 Download Report", command=self.download_report,
                                font=self.button_font, bg='#27ae60', fg='white',
                                activebackground='#219150', activeforeground='white',
                                relief='flat', bd=0, cursor='hand2', padx=20, pady=12)
        download_btn.pack(side="right", padx=(15, 0))
        
        # New prediction button
        new_btn = tk.Button(button_frame, text="🔬 New Analysis", command=self.new_prediction,
                           font=self.button_font, bg='#3498db', fg='white',
                           activebackground='#2980b9', activeforeground='white',
                           relief='flat', bd=0, cursor='hand2', padx=20, pady=12)
        new_btn.pack(side="right", padx=(15, 0))
        
        # Dashboard button
        dashboard_btn = tk.Button(button_frame, text="🏠 Dashboard", command=self.back_to_dashboard,
                                 font=self.button_font, bg='#95a5a6', fg='white',
                                 activebackground='#7f8c8d', activeforeground='white',
                                 relief='flat', bd=0, cursor='hand2', padx=20, pady=12)
        dashboard_btn.pack(side="right")
        
        # Add hover effects
        self.add_button_hover_effect(download_btn, '#27ae60', '#219150')
        self.add_button_hover_effect(new_btn, '#3498db', '#2980b9')
        self.add_button_hover_effect(dashboard_btn, '#95a5a6', '#7f8c8d')

    def add_button_hover_effect(self, button, normal_color, hover_color):
        """Add hover effects to buttons"""
        def on_enter(event):
            button.configure(bg=hover_color)
            
        def on_leave(event):
            button.configure(bg=normal_color)
        
        button.bind('<Enter>', on_enter)
        button.bind('<Leave>', on_leave)
        
    def new_prediction(self):
        self.window.destroy()
        self.app.show_prediction_form(self.username)
        
    def back_to_dashboard(self):
        print("[DEBUG] Return to Dashboard button clicked in PredictionResultWindow")
        self.window.destroy()
        self.app.show_dashboard(self.username)

    def toggle_theme(self):
        set_theme('light' if self.theme['header_bg'] == '#23272b' else 'dark')
        self.reload_theme()

    def download_report(self):
        """Download comprehensive PDF report with elegant styling"""
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        from reportlab.lib.utils import ImageReader
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.units import inch
        from datetime import datetime
        from tkinter import filedialog
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf", 
            filetypes=[("PDF files", "*.pdf")],
            title="Save Heart Disease Assessment Report",
            initialname=f"Heart_Disease_Report_{self.username}_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf"
        )
        
        if not file_path:
            return
        
        try:
            # Create PDF document
            doc = SimpleDocTemplate(file_path, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=72)
            story = []
            
            # Get styles
            styles = getSampleStyleSheet()
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                spaceAfter=30,
                alignment=1,  # Center alignment
                textColor=colors.HexColor('#2c3e50')
            )
            
            subtitle_style = ParagraphStyle(
                'CustomSubtitle',
                parent=styles['Normal'],
                fontSize=14,
                spaceAfter=20,
                alignment=1,  # Center alignment
                textColor=colors.HexColor('#7f8c8d')
            )
            
            heading_style = ParagraphStyle(
                'CustomHeading',
                parent=styles['Heading2'],
                fontSize=16,
                spaceAfter=12,
                textColor=colors.HexColor('#2c3e50')
            )
            
            # Title
            story.append(Paragraph("HEART DISEASE RISK ASSESSMENT REPORT", title_style))
            story.append(Paragraph("Comprehensive Machine Learning Analysis", subtitle_style))
            story.append(Spacer(1, 20))
            
            # Patient Information
            story.append(Paragraph("PATIENT INFORMATION", heading_style))
            patient_info = [
                f"<b>Patient ID:</b> {self.username}",
                f"<b>Assessment Date:</b> {datetime.now().strftime('%B %d, %Y')}",
                f"<b>Assessment Time:</b> {datetime.now().strftime('%I:%M %p')}"
            ]
            for info in patient_info:
                story.append(Paragraph(info, styles['Normal']))
            story.append(Spacer(1, 20))
            
            # Main Result Section
            main_pred = self.results['RandomForest']['prediction']
            main_prob = self.results['RandomForest']['probability']
            
            if main_pred == 1:
                risk_text = "HIGH RISK"
                risk_color = colors.HexColor('#e74c3c')
            else:
                risk_text = "LOW RISK"
                risk_color = colors.HexColor('#27ae60')
            
            # Risk assessment with colored background
            risk_style = ParagraphStyle(
                'RiskStyle',
                parent=styles['Normal'],
                fontSize=18,
                alignment=1,  # Center alignment
                textColor=colors.white,
                backColor=risk_color,
                spaceAfter=10,
                spaceBefore=10,
                leftIndent=50,
                rightIndent=50
            )
            
            story.append(Paragraph(f"<b>RISK LEVEL: {risk_text}</b>", risk_style))
            story.append(Paragraph(f"<b>Confidence: {main_prob:.1%}</b>", risk_style))
            story.append(Spacer(1, 20))
            
            # Clinical Input Data
            story.append(Paragraph("CLINICAL INPUT DATA", heading_style))
            
            FEATURE_NAMES = {
                'age': 'Age (years)',
                'sex': 'Gender (1=Male, 0=Female)',
                'cp': 'Chest Pain Type (0-3)',
                'trestbps': 'Resting Blood Pressure (mm Hg)',
                'chol': 'Serum Cholesterol (mg/dl)',
                'fbs': 'Fasting Blood Sugar >120mg/dl (1=Yes, 0=No)',
                'restecg': 'Resting ECG Results (0-2)',
                'thalach': 'Maximum Heart Rate Achieved',
                'exang': 'Exercise Induced Angina (1=Yes, 0=No)',
                'oldpeak': 'ST Depression from Exercise',
                'slope': 'Peak Exercise ST Segment Slope (0-2)',
                'ca': 'Major Vessels Colored by Fluoroscopy (0-3)',
                'thal': 'Thalassemia (0-3)'
            }
            
            # Create table for input data
            input_data = [['Parameter', 'Value']]
            for feature, value in zip(FEATURES, self.inputs):
                feature_name = FEATURE_NAMES.get(feature, feature)
                input_data.append([feature_name, str(value)])
            
            input_table = Table(input_data, colWidths=[4*inch, 2*inch])
            input_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ecf0f1')),
                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#bdc3c7')),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 10),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#ecf0f1')])
            ]))
            
            story.append(input_table)
            story.append(Spacer(1, 20))
            
            # Algorithm Comparison
            story.append(Paragraph("ALGORITHM COMPARISON", heading_style))
            
            # Create table for algorithm comparison
            algo_data = [['Algorithm', 'Prediction', 'Confidence', 'Agreement']]
            consensus_count = sum(1 for res in self.results.values() if res['prediction'] == main_pred)
            total_models = len(self.results)
            
            for alg, res in self.results.items():
                pred_text = "HIGH RISK" if res['prediction'] == 1 else "LOW RISK"
                agreement = "✓" if res['prediction'] == main_pred else "✗"
                algo_data.append([alg, pred_text, f"{res['probability']:.1%}", agreement])
            
            algo_table = Table(algo_data, colWidths=[2*inch, 1.5*inch, 1.5*inch, 1*inch])
            algo_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ecf0f1')),
                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#bdc3c7')),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 10),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#ecf0f1')])
            ]))
            
            story.append(algo_table)
            story.append(Spacer(1, 10))
            
            # Model consensus
            consensus_style = ParagraphStyle(
                'ConsensusStyle',
                parent=styles['Normal'],
                fontSize=12,
                textColor=colors.HexColor('#2c3e50'),
                spaceAfter=20
            )
            story.append(Paragraph(f"<b>MODEL CONSENSUS:</b> {consensus_count}/{total_models} algorithms agree", consensus_style))
            
            # Health Recommendations
            story.append(Paragraph("HEALTH RECOMMENDATIONS", heading_style))
            
            if main_pred == 1:
                recommendations = [
                    "• Consult a cardiologist immediately for comprehensive evaluation",
                    "• Monitor blood pressure, cholesterol, and heart rate regularly",
                    "• Follow a heart-healthy diet (low sodium, low cholesterol)",
                    "• Take prescribed medications exactly as directed",
                    "• Quit smoking immediately and limit alcohol consumption",
                    "• Exercise only under medical supervision"
                ]
            else:
                recommendations = [
                    "• Maintain current healthy lifestyle habits",
                    "• Continue regular exercise routine (150+ minutes/week)",
                    "• Follow balanced diet rich in fruits and vegetables", 
                    "• Schedule annual preventive health screenings",
                    "• Maintain healthy sleep patterns (7-9 hours/night)",
                    "• Practice stress management techniques"
                ]
            
            for rec in recommendations:
                story.append(Paragraph(rec, styles['Normal']))
            
            story.append(Spacer(1, 20))
            
            # Disclaimer
            disclaimer_style = ParagraphStyle(
                'DisclaimerStyle',
                parent=styles['Normal'],
                fontSize=10,
                textColor=colors.HexColor('#e74c3c'),
                spaceAfter=10
            )
            
            story.append(Paragraph("<b>IMPORTANT DISCLAIMER</b>", disclaimer_style))
            
            disclaimer_text = [
                "This assessment is for educational and informational purposes only.",
                "Results should not replace professional medical advice, diagnosis, or treatment.",
                "Always consult qualified healthcare professionals for medical decisions.",
                "Machine learning predictions may not be 100% accurate in all cases."
            ]
            
            for line in disclaimer_text:
                story.append(Paragraph(line, styles['Normal']))
            
            # Footer
            footer_style = ParagraphStyle(
                'FooterStyle',
                parent=styles['Normal'],
                fontSize=9,
                textColor=colors.HexColor('#7f8c8d'),
                alignment=1,  # Center alignment
                spaceBefore=30
            )
            
            story.append(Paragraph(f"Generated by Heart Disease Analysis System | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", footer_style))
            
            # Build PDF
            doc.build(story)
            
            # Show success message
            self.show_elegant_success("Report Downloaded", 
                                    f"Your comprehensive assessment report has been saved successfully!\n\nLocation: {file_path}")
            
        except Exception as e:
            self.show_elegant_error("Download Failed", 
                                   f"An error occurred while generating the report:\n{str(e)}")

    def show_elegant_success(self, title, message):
        """Show success message with elegant styling"""
        self.show_elegant_dialog(title, message, "✅", "#27ae60")
    
    def show_elegant_error(self, title, message):
        """Show error message with elegant styling"""
        self.show_elegant_dialog(title, message, "⚠", "#e74c3c")
    
    def show_elegant_dialog(self, title, message, icon, color):
        """Show dialog with elegant styling"""
        dialog = tk.Toplevel(self.window)
        dialog.title(title)
        dialog.geometry("450x200")
        dialog.configure(bg='white')
        dialog.resizable(False, False)
        dialog.transient(self.window)
        dialog.grab_set()
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (450 // 2)
        y = (dialog.winfo_screenheight() // 2) - (200 // 2)
        dialog.geometry(f"450x200+{x}+{y}")
        
        # Dialog content
        content_frame = tk.Frame(dialog, bg='white')
        content_frame.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Icon
        icon_label = tk.Label(content_frame, text=icon, font=('Segoe UI', 32), 
                             fg=color, bg='white')
        icon_label.pack(pady=(0, 15))
        
        # Title
        title_label = tk.Label(content_frame, text=title, font=('Segoe UI', 16, 'bold'), 
                              fg='#2c3e50', bg='white')
        title_label.pack(pady=(0, 10))
        
        # Message
        msg_label = tk.Label(content_frame, text=message, font=('Segoe UI', 11), 
                            fg='#7f8c8d', bg='white', wraplength=390, justify='center')
        msg_label.pack(pady=(0, 20))
        
        # OK button
        ok_btn = tk.Button(content_frame, text="OK", command=dialog.destroy,
                          font=('Segoe UI', 12, 'bold'), bg=color, fg='white',
                          relief='flat', bd=0, cursor='hand2', padx=25, pady=8)
        ok_btn.pack()
        
        self.add_button_hover_effect(ok_btn, color, self.darken_color(color))
    
    def darken_color(self, hex_color):
        """Darken a hex color for hover effects"""
        color_map = {
            "#27ae60": "#219150",
            "#e74c3c": "#c0392b",
            "#3498db": "#2980b9",
            "#95a5a6": "#7f8c8d"
        }
        return color_map.get(hex_color, hex_color)