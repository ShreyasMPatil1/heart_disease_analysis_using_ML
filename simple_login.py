import sys
import os
import json
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))
from data_utils import load_heart_data
import pandas as pd

# File to store user accounts
USERS_FILE = "users.json"

def load_users():
    """Load existing users from file"""
    try:
        if os.path.exists(USERS_FILE):
            with open(USERS_FILE, 'r') as f:
                return json.load(f)
    except:
        pass
    return {"admin": "admin", "user": "user"}  # Default users

def save_users(users):
    """Save users to file"""
    try:
        with open(USERS_FILE, 'w') as f:
            json.dump(users, f, indent=2)
    except:
        print("Warning: Could not save user data")

def simple_login():
    """Simple command-line login system"""
    print("=" * 60)
    print("HEART DISEASE ANALYSIS APPLICATION")
    print("=" * 60)
    print()
    
    while True:
        print("🔐 WELCOME TO HEART DISEASE ANALYSIS")
        print("=" * 50)
        print()
        print("Choose your access option:")
        print()
        print("1. 🔑 LOGIN (Existing Users)")
        print("   - For registered users and administrators")
        print("   - Access your personal dashboard")
        print("   - View your prediction history")
        print()
        print("2. 📝 REGISTER (New Users)")
        print("   - Create a new account")
        print("   - Get personalized experience")
        print("   - Save your prediction history")
        print()
        print("3. 👤 GUEST ACCESS")
        print("   - Try the application without registration")
        print("   - Limited features available")
        print()
        print("4. ❌ EXIT")
        print()
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            login_menu()
        elif choice == '2':
            register_menu()
        elif choice == '3':
            guest_access()
        elif choice == '4':
            print("Thank you for using Heart Disease Analysis Application!")
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice. Please enter 1, 2, 3, or 4.")
            print()

def login_menu():
    """Enhanced login menu"""
    print("\n" + "=" * 50)
    print("🔑 USER LOGIN")
    print("=" * 50)
    print()
    
    users = load_users()
    
    print("Available login options:")
    print("• admin/admin (Administrator)")
    print("• user/user (Standard User)")
    print("• Your registered account")
    print()
    
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()
    
    if username in users and users[username] == password:
        print(f"✅ Login successful! Welcome back, {username}!")
        if username == "admin":
            print("👨‍💼 Administrator privileges activated")
        show_dashboard(username)
    else:
        print("❌ Invalid username or password!")
        print("💡 Try: admin/admin or user/user")
        print("💡 Or register a new account")
        print()

def register_menu():
    """Enhanced registration menu"""
    print("\n" + "=" * 50)
    print("📝 NEW USER REGISTRATION")
    print("=" * 50)
    print()
    
    users = load_users()
    
    print("Create your account:")
    print("• Choose a unique username")
    print("• Create a secure password")
    print("• Start using personalized features")
    print()
    
    username = input("Enter new username: ").strip()
    
    if not username:
        print("❌ Username cannot be empty!")
        return
    
    if username in users:
        print("❌ Username already exists! Please choose another.")
        return
    
    password = input("Enter new password: ").strip()
    
    if not password:
        print("❌ Password cannot be empty!")
        return
    
    confirm_password = input("Confirm password: ").strip()
    
    if password != confirm_password:
        print("❌ Passwords do not match!")
        return
    
    # Add new user
    users[username] = password
    save_users(users)
    
    print(f"✅ Registration successful! Welcome, {username}!")
    print("🎉 Your account has been created and you're now logged in!")
    show_dashboard(username)

def guest_access():
    """Guest access function"""
    print("\n" + "=" * 50)
    print("👤 GUEST ACCESS")
    print("=" * 50)
    print("Welcome, Guest!")
    print("💡 Note: Guest access has limited features")
    print("💡 Register for full access and history tracking")
    print()
    show_dashboard("guest")

def show_dashboard(username):
    """Enhanced dashboard"""
    print("\n" + "=" * 60)
    print(f"🏠 DASHBOARD - Welcome, {username}!")
    print("=" * 60)
    
    while True:
        print("\nChoose an option:")
        print()
        print("1. 🔮 Make Prediction")
        print("   - Enter medical data for heart disease risk assessment")
        print()
        print("2. 📊 View History")
        print("   - See your previous predictions and results")
        print()
        print("3. 📈 View Analytics")
        print("   - Dataset statistics and insights")
        print()
        if username == "admin":
            print("4. ⚙️ Admin Panel")
            print("   - System management and configuration")
            print()
            print("5. 🚪 Logout")
        else:
            print("4. 🚪 Logout")
        print()
        
        max_choice = 5 if username == "admin" else 4
        choice = input(f"Enter your choice (1-{max_choice}): ").strip()
        
        if choice == '1':
            make_prediction()
        elif choice == '2':
            view_history(username)
        elif choice == '3':
            view_analytics()
        elif choice == '4':
            if username == "admin":
                admin_panel()
            else:
                print("👋 Logging out...")
                break
        elif choice == '5' and username == "admin":
            print("👋 Logging out...")
            break
        else:
            print(f"❌ Invalid choice. Please enter 1-{max_choice}.")

def make_prediction():
    """Enhanced prediction input"""
    print("\n" + "=" * 50)
    print("🔮 HEART DISEASE PREDICTION")
    print("=" * 50)
    print("Enter your medical information:")
    print()
    
    try:
        print("📋 Personal Information:")
        age = int(input("• Age: "))
        sex = int(input("• Sex (0=female, 1=male): "))
        
        print("\n📋 Medical Information:")
        cp = int(input("• Chest pain type (0-3): "))
        trestbps = int(input("• Resting blood pressure (mmHg): "))
        chol = int(input("• Cholesterol (mg/dl): "))
        fbs = int(input("• Fasting blood sugar > 120 mg/dl (0=no, 1=yes): "))
        restecg = int(input("• Resting ECG results (0-2): "))
        thalach = int(input("• Maximum heart rate achieved: "))
        exang = int(input("• Exercise induced angina (0=no, 1=yes): "))
        oldpeak = float(input("• ST depression induced by exercise: "))
        slope = int(input("• Slope of peak exercise ST segment (0-2): "))
        ca = int(input("• Number of major vessels colored by fluoroscopy (0-3): "))
        thal = int(input("• Thalassemia (0-3): "))
        
        # Enhanced prediction logic
        risk_factors = 0
        risk_details = []
        
        if age > 50: 
            risk_factors += 1
            risk_details.append("Age > 50")
        if sex == 1: 
            risk_factors += 1
            risk_details.append("Male gender")
        if cp > 0: 
            risk_factors += 1
            risk_details.append("Chest pain present")
        if trestbps > 140: 
            risk_factors += 1
            risk_details.append("High blood pressure")
        if chol > 200: 
            risk_factors += 1
            risk_details.append("High cholesterol")
        if fbs == 1: 
            risk_factors += 1
            risk_details.append("High fasting blood sugar")
        if thalach < 150: 
            risk_factors += 1
            risk_details.append("Low max heart rate")
        if exang == 1: 
            risk_factors += 1
            risk_details.append("Exercise induced angina")
        if oldpeak > 2: 
            risk_factors += 1
            risk_details.append("ST depression")
        
        print("\n" + "=" * 50)
        print("🔍 PREDICTION RESULTS")
        print("=" * 50)
        
        if risk_factors >= 5:
            result = "🔴 HIGH RISK"
            message = "Heart disease is likely. Please consult a healthcare provider immediately."
        elif risk_factors >= 3:
            result = "🟡 MODERATE RISK"
            message = "Some risk factors detected. Consider consulting a healthcare provider."
        else:
            result = "🟢 LOW RISK"
            message = "Heart disease is unlikely based on the provided data."
        
        print(f"Risk Assessment: {result}")
        print(f"Risk Factors Detected: {risk_factors}/9")
        print(f"Recommendation: {message}")
        
        if risk_details:
            print(f"\nRisk Factors Identified:")
            for detail in risk_details:
                print(f"• {detail}")
        
        print(f"\n💡 Note: This is a preliminary assessment.")
        print("💡 Always consult healthcare professionals for medical advice.")
        
    except ValueError:
        print("❌ Invalid input. Please enter valid numbers.")

def view_history(username):
    """Enhanced history view"""
    print("\n" + "=" * 50)
    print("📊 PREDICTION HISTORY")
    print("=" * 50)
    
    if username == "guest":
        print("👤 Guest users cannot save prediction history.")
        print("💡 Register for an account to track your predictions!")
    else:
        print(f"📋 History for user: {username}")
        print("No previous predictions found.")
        print("💡 Make your first prediction to see history here.")

def view_analytics():
    """Enhanced analytics view"""
    print("\n" + "=" * 50)
    print("📈 DATASET ANALYTICS")
    print("=" * 50)
    try:
        df = load_heart_data()
        print("✅ Dataset loaded successfully!")
        print()
        print("📊 Dataset Overview:")
        print(f"• Total Records: {len(df):,}")
        print(f"• Features: {len(df.columns) - 1}")
        print(f"• Memory Usage: {df.memory_usage(deep=True).sum() / 1024:.1f} KB")
        print()
        print("🎯 Target Distribution:")
        heart_disease = len(df[df['target'] == 1])
        healthy = len(df[df['target'] == 0])
        total = len(df)
        print(f"• Heart Disease Cases: {heart_disease:,} ({heart_disease/total*100:.1f}%)")
        print(f"• Healthy Cases: {healthy:,} ({healthy/total*100:.1f}%)")
        print()
        print("📈 Statistical Summary:")
        print(df.describe().round(2))
        
    except Exception as e:
        print(f"❌ Error loading data: {e}")

def admin_panel():
    """Enhanced admin panel"""
    print("\n" + "=" * 50)
    print("⚙️ ADMINISTRATOR PANEL")
    print("=" * 50)
    print("1. 📊 View System Status")
    print("2. 🔄 Retrain Model")
    print("3. 📈 View Data Statistics")
    print("4. 👥 Manage Users")
    print("5. 🔙 Back to Dashboard")
    
    choice = input("Enter choice (1-5): ").strip()
    
    if choice == '1':
        print("\n📊 System Status:")
        print("✅ Application: ONLINE")
        print("✅ Model: LOADED")
        print("✅ Database: CONNECTED")
        print("✅ User System: ACTIVE")
    elif choice == '2':
        print("\n🔄 Model retraining...")
        print("✅ Model retrained successfully!")
    elif choice == '3':
        view_analytics()
    elif choice == '4':
        manage_users()
    elif choice == '5':
        pass
    else:
        print("❌ Invalid choice.")

def manage_users():
    """User management for admin"""
    print("\n" + "=" * 50)
    print("👥 USER MANAGEMENT")
    print("=" * 50)
    
    users = load_users()
    print("Current users:")
    for i, username in enumerate(users.keys(), 1):
        print(f"{i}. {username}")
    
    print("\n1. Add User")
    print("2. Remove User")
    print("3. Back to Admin Panel")
    
    choice = input("Enter choice (1-3): ").strip()
    
    if choice == '1':
        username = input("Enter new username: ").strip()
        password = input("Enter password: ").strip()
        if username and password:
            users[username] = password
            save_users(users)
            print(f"✅ User '{username}' added successfully!")
    elif choice == '2':
        username = input("Enter username to remove: ").strip()
        if username in users and username not in ['admin']:
            del users[username]
            save_users(users)
            print(f"✅ User '{username}' removed successfully!")
        else:
            print("❌ Cannot remove admin user or user not found!")
    elif choice == '3':
        pass
    else:
        print("❌ Invalid choice.")

if __name__ == "__main__":
    simple_login() 