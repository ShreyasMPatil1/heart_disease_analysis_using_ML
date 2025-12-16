import tkinter as tk
from tkinter import ttk
import json
import os
from assets.theme import _theme_manager

class MedicationManagementWindow(tk.Toplevel):
    def __init__(self, parent, username):
        super().__init__(parent)
        self.username = username
        self.parent = parent
        self.title("Medication Management")
        self.geometry("900x600")
        
        # Initialize theme
        self.theme_manager = _theme_manager
        self.theme = self.theme_manager.get_theme()
        
        # Configure window with theme
        self.configure(bg=self.theme['main_bg'])
        
        # Make window maximized
        self.state('zoomed')
        self.lift()
        self.focus_force()

        # Main Frame with theme
        main_frame = tk.Frame(self, bg=self.theme['main_bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Header with title and return button
        header_frame = tk.Frame(main_frame, bg=self.theme['main_bg'])
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Title
        title_label = tk.Label(header_frame, text="Manage Your Medications", font=("Helvetica", 22, "bold"), 
                              fg=self.theme['accent'], bg=self.theme['main_bg'])
        title_label.pack(side=tk.LEFT)
        
        # Return to Dashboard button
        return_btn = tk.Button(header_frame, text="← Return to Dashboard", command=self.return_to_dashboard,
                              font=("Helvetica", 12, "bold"), bg=self.theme['button_bg'], fg=self.theme['button_fg'],
                              relief='flat', bd=0, cursor='hand2', padx=15, pady=8)
        return_btn.pack(side=tk.RIGHT, padx=(20, 0))

        # Form Frame for adding new medications
        form_frame = tk.LabelFrame(main_frame, text="Add New Medication", 
                                  font=("Helvetica", 12, "bold"), fg=self.theme['accent'], bg=self.theme['main_bg'])
        form_frame.pack(fill=tk.X, pady=(0, 20), padx=15)

        fields = ["Drug Name", "Dosage (e.g., 50mg)", "Frequency (e.g., Twice a day)", "Start Date (YYYY-MM-DD)", "End Date (YYYY-MM-DD)"]
        self.entries = {}

        for i, field in enumerate(fields):
            label = tk.Label(form_frame, text=field, font=("Helvetica", 10), 
                           fg=self.theme['text_fg'], bg=self.theme['main_bg'])
            label.grid(row=i, column=0, sticky=tk.W, padx=5, pady=5)
            entry = tk.Entry(form_frame, width=40, bg=self.theme['entry_bg'], fg=self.theme['entry_fg'],
                           relief='solid', bd=1)
            entry.grid(row=i, column=1, sticky=tk.W, padx=5, pady=5)
            self.entries[field] = entry

        add_button = tk.Button(form_frame, text="Add Medication", command=self.add_medication,
                              font=("Helvetica", 12, "bold"), bg=self.theme['success'], fg='white',
                              relief='flat', bd=0, cursor='hand2', padx=15, pady=8)
        add_button.grid(row=len(fields), column=0, columnspan=2, pady=10)

        # Treeview for displaying medications
        tree_container = tk.LabelFrame(main_frame, text="Your Medication Schedule", 
                                     font=("Helvetica", 12, "bold"), fg=self.theme['accent'], bg=self.theme['main_bg'])
        tree_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        columns = ("drug_name", "dosage", "frequency", "start_date", "end_date")
        self.tree = ttk.Treeview(tree_container, columns=columns, show="headings")
        
        for col in columns:
            self.tree.heading(col, text=col.replace('_', ' ').title())

        self.tree.pack(fill=tk.BOTH, expand=True)

        self.load_medications()
        
        # Bind window close event to restore dashboard
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

    def on_closing(self):
        """Handle window closing event"""
        self.return_to_dashboard()

    def return_to_dashboard(self):
        """Return to dashboard by closing this window"""
        # Restore dashboard and close this window
        if hasattr(self, 'dashboard_ref'):
            # Ensure dashboard uses current theme
            if hasattr(self.dashboard_ref, 'theme_manager'):
                self.dashboard_ref.theme_manager = self.theme_manager
                self.dashboard_ref.theme = self.theme_manager.get_theme()
            self.dashboard_ref.window.deiconify()
            self.dashboard_ref.window.lift()
            self.dashboard_ref.window.focus_force()
            self.dashboard_ref.window.state('zoomed')
        self.destroy()

    def get_medication_filepath(self):
        return os.path.join('data', f'{self.username}_medications.json')

    def load_medications(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        filepath = self.get_medication_filepath()
        if not os.path.exists(filepath):
            return
        with open(filepath, 'r') as f:
            medications = json.load(f)
        for med in medications:
            self.tree.insert('', tk.END, values=list(med.values()))

    def add_medication(self):
        new_med = {key.replace(' ', '_').lower(): entry.get() for key, entry in self.entries.items()}
        
        filepath = self.get_medication_filepath()
        medications = []
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                medications = json.load(f)
        
        medications.append(new_med)

        with open(filepath, 'w') as f:
            json.dump(medications, f, indent=4)

        self.load_medications()
        for entry in self.entries.values():
            entry.delete(0, tk.END)
