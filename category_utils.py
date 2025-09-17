#!/usr/bin/env python3
"""
Tulu Character Recognition - Category Management Utilities
Consolidated utility functions for managing categories.pkl file
"""

import pickle
import tensorflow as tf
import os

def show_current_mapping():
    """Display current category mapping"""
    try:
        with open("categories.pkl", "rb") as f:
            categories = pickle.load(f)
        
        print("Current category mapping:")
        print("=" * 50)
        for i, category in enumerate(categories):
            print(f"{i:2d}: {category}")
        print("=" * 50)
        print(f"Total categories: {len(categories)}")
        return categories
    except FileNotFoundError:
        print("categories.pkl not found!")
        return None

def check_model_categories_match():
    """Check if model output matches categories count"""
    try:
        model = tf.keras.models.load_model("CNN_model.h5")
        with open("categories.pkl", "rb") as f:
            categories = pickle.load(f)
        
        model_classes = model.output_shape[1]
        categories_count = len(categories)
        
        print(f"Model expects: {model_classes} classes")
        print(f"Categories has: {categories_count} items")
        print(f"Match: {model_classes == categories_count}")
        
        return model_classes, categories_count
    except Exception as e:
        print(f"Error checking model/categories: {e}")
        return None, None

def create_standard_mapping():
    """Create the standard 58-category mapping for Tulu characters"""
    standard_categories = [
        '10', '100', '2', '3', '4', '5', '6', '7', '8', '9',           # 0-9
        'a', 'aa', 'ae', 'aha', 'ai', 'am', 'au',                     # 10-16
        'ba', 'bha', 'cha', 'chha', 'da', 'dda', 'ddha', 'dha',       # 17-24
        'e', 'ee', 'ga', 'gha', 'ha', 'i', 'inya',                    # 25-31
        'ja', 'jha', 'ka', 'kha',                                      # 32-35
        'la',                                                          # 36
        'la',                                                          # 37 (duplicate)
        'ma',                                                          # 38
        'na', 'nna', 'nya', 'o', 'oo', 'pa', 'pha', 'ra', 'ru',      # 39-47
        'sa', 'sha', 'shha', 'ta', 'tau', 'tha',                      # 48-53
        'thau', 'u', 'va', 'ya'                                        # 54-57
    ]
    
    # Backup current if exists
    if os.path.exists("categories.pkl"):
        with open("categories.pkl", "rb") as f:
            current = pickle.load(f)
        with open("categories_backup.pkl", "wb") as f:
            pickle.dump(current, f)
        print("Current categories backed up to categories_backup.pkl")
    
    # Save standard mapping
    with open("categories.pkl", "wb") as f:
        pickle.dump(standard_categories, f)
    
    print(f"Created standard mapping: {len(standard_categories)} categories")
    return standard_categories

def fix_alphabetical_order():
    """Sort categories alphabetically (use with caution)"""
    try:
        with open("categories.pkl", "rb") as f:
            categories = pickle.load(f)
        
        sorted_categories = sorted(categories)
        
        # Backup original
        with open("categories_before_sort.pkl", "wb") as f:
            pickle.dump(categories, f)
        
        # Save sorted
        with open("categories.pkl", "wb") as f:
            pickle.dump(sorted_categories, f)
        
        print("Categories sorted alphabetically")
        print("Original backed up to categories_before_sort.pkl")
        return sorted_categories
    except Exception as e:
        print(f"Error sorting categories: {e}")
        return None

def restore_from_backup(backup_file="categories_backup.pkl"):
    """Restore categories from backup file"""
    try:
        with open(backup_file, "rb") as f:
            backup_categories = pickle.load(f)
        
        with open("categories.pkl", "wb") as f:
            pickle.dump(backup_categories, f)
        
        print(f"Restored categories from {backup_file}")
        return backup_categories
    except FileNotFoundError:
        print(f"Backup file {backup_file} not found!")
        return None

def main():
    """Interactive menu for category management"""
    while True:
        print("\n" + "="*50)
        print("Tulu Character Recognition - Category Manager")
        print("="*50)
        print("1. Show current mapping")
        print("2. Check model/categories match")
        print("3. Create standard mapping")
        print("4. Sort alphabetically")
        print("5. Restore from backup")
        print("6. Exit")
        
        choice = input("\nEnter choice (1-6): ").strip()
        
        if choice == '1':
            show_current_mapping()
        elif choice == '2':
            check_model_categories_match()
        elif choice == '3':
            create_standard_mapping()
        elif choice == '4':
            fix_alphabetical_order()
        elif choice == '5':
            backup_file = input("Backup filename (default: categories_backup.pkl): ").strip()
            if not backup_file:
                backup_file = "categories_backup.pkl"
            restore_from_backup(backup_file)
        elif choice == '6':
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
