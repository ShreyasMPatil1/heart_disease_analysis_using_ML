#!/usr/bin/env python3
"""
User Data Migration Utility
Merges users from CSV and JSON files into a single JSON file.
"""

import os
import json
import csv
import sys

def migrate_users():
    """Migrate users from CSV to JSON and merge with existing JSON"""
    
    # File paths
    csv_file = os.path.join(os.path.dirname(__file__), "data", "users.csv")
    json_file = os.path.join(os.path.dirname(__file__), "gui", "users.json")
    output_file = os.path.join(os.path.dirname(__file__), "gui", "users.json")
    
    print("🔄 User Data Migration Utility")
    print("=" * 50)
    
    # Load existing JSON users
    json_users = {}
    if os.path.exists(json_file):
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                json_users = json.load(f)
            print(f"📄 Loaded {len(json_users)} users from JSON")
        except Exception as e:
            print(f"⚠️ Warning: Could not load JSON users: {e}")
    
    # Load CSV users
    csv_users = {}
    if os.path.exists(csv_file):
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    username = row.get('username', '').strip()
                    password = row.get('password', '').strip()
                    if username and password:
                        csv_users[username] = password
            print(f"📄 Loaded {len(csv_users)} users from CSV")
        except Exception as e:
            print(f"⚠️ Warning: Could not load CSV users: {e}")
    
    # Merge users (JSON takes precedence for conflicts)
    merged_users = {**csv_users, **json_users}
    
    # Save merged data
    try:
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(merged_users, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Successfully merged {len(merged_users)} users")
        print(f"📁 Saved to: {output_file}")
        
        # Show user list
        print("\n📋 Current Users:")
        for i, (username, password) in enumerate(merged_users.items(), 1):
            print(f"  {i}. {username}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error saving merged users: {e}")
        return False

def backup_csv():
    """Create a backup of the CSV file"""
    csv_file = os.path.join(os.path.dirname(__file__), "data", "users.csv")
    backup_file = os.path.join(os.path.dirname(__file__), "data", "users_backup.csv")
    
    if os.path.exists(csv_file):
        try:
            import shutil
            shutil.copy2(csv_file, backup_file)
            print(f"💾 Backup created: {backup_file}")
            return True
        except Exception as e:
            print(f"❌ Error creating backup: {e}")
            return False
    return False

if __name__ == "__main__":
    print("🚀 Starting user data migration...")
    
    # Create backup
    backup_csv()
    
    # Migrate users
    if migrate_users():
        print("\n🎉 Migration completed successfully!")
        print("💡 The application will now use the merged user data.")
    else:
        print("\n❌ Migration failed!")
        sys.exit(1) 