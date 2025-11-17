#!/usr/bin/env python3
"""
Populate Food Waste Minimization database with sample ingredients and recipes.
Run this after starting the application to load example data.
"""

import sqlite3
from pathlib import Path
from datetime import datetime, timedelta
import sys

# Database path
DB_PATH = Path(__file__).parent / "backend" / "data" / "items.db"

# Sample ingredients data with expiry dates
SAMPLE_ITEMS = [
    # Vegetables
    {
        "name": "Spinach",
        "quantity": 200,
        "category": "Vegetables",
        "expiry_days": 2,
        "recipe": "Spinach Pasta, Spinach Salad, Smoothies"
    },
    {
        "name": "Broccoli",
        "quantity": 500,
        "category": "Vegetables",
        "expiry_days": 3,
        "recipe": "Roasted Broccoli, Broccoli Cheese Soup, Stir-fry"
    },
    {
        "name": "Tomatoes",
        "quantity": 600,
        "category": "Vegetables",
        "expiry_days": 4,
        "recipe": "Tomato Sauce, Salsa, Caprese Salad, Soups"
    },
    {
        "name": "Carrots",
        "quantity": 800,
        "category": "Vegetables",
        "expiry_days": 7,
        "recipe": "Carrot Cake, Roasted Carrots, Stir-fry, Soups"
    },
    {
        "name": "Bell Peppers",
        "quantity": 400,
        "category": "Vegetables",
        "expiry_days": 5,
        "recipe": "Fajitas, Stir-fry, Stuffed Peppers, Salads"
    },
    
    # Fruits
    {
        "name": "Strawberries",
        "quantity": 300,
        "category": "Fruits",
        "expiry_days": 2,
        "recipe": "Jam, Smoothies, Desserts, Fresh salads"
    },
    {
        "name": "Bananas",
        "quantity": 600,
        "category": "Fruits",
        "expiry_days": 3,
        "recipe": "Banana Bread, Smoothies, Pancakes, Ice cream"
    },
    {
        "name": "Apples",
        "quantity": 800,
        "category": "Fruits",
        "expiry_days": 10,
        "recipe": "Apple Pie, Applesauce, Salads, Baking"
    },
    {
        "name": "Blueberries",
        "quantity": 250,
        "category": "Fruits",
        "expiry_days": 3,
        "recipe": "Muffins, Smoothies, Pancakes, Jams"
    },
    {
        "name": "Oranges",
        "quantity": 1000,
        "category": "Fruits",
        "expiry_days": 12,
        "recipe": "Orange Juice, Salads, Desserts, Marinades"
    },
    
    # Dairy
    {
        "name": "Milk",
        "quantity": 1000,
        "category": "Dairy",
        "expiry_days": 5,
        "recipe": "Cooking, Coffee, Cereals, Baking"
    },
    {
        "name": "Yogurt",
        "quantity": 500,
        "category": "Dairy",
        "expiry_days": 7,
        "recipe": "Parfaits, Smoothies, Marinades, Sauces"
    },
    {
        "name": "Cheese",
        "quantity": 300,
        "category": "Dairy",
        "expiry_days": 20,
        "recipe": "Pasta, Sandwiches, Pizzas, Quesadillas"
    },
    {
        "name": "Butter",
        "quantity": 200,
        "category": "Dairy",
        "expiry_days": 30,
        "recipe": "Baking, Cooking, Toast, Sauces"
    },
    {
        "name": "Eggs",
        "quantity": 1200,
        "category": "Dairy",
        "expiry_days": 21,
        "recipe": "Scrambled, Omelets, Baking, Pasta"
    },
    
    # Proteins
    {
        "name": "Chicken Breast",
        "quantity": 800,
        "category": "Proteins",
        "expiry_days": 2,
        "recipe": "Grilled Chicken, Chicken Curry, Stir-fry, Soups"
    },
    {
        "name": "Ground Beef",
        "quantity": 500,
        "category": "Proteins",
        "expiry_days": 2,
        "recipe": "Burgers, Tacos, Bolognese, Meatballs"
    },
    {
        "name": "Salmon",
        "quantity": 400,
        "category": "Proteins",
        "expiry_days": 1,
        "recipe": "Baked Salmon, Salmon Pasta, Sushi, Salads"
    },
    {
        "name": "Tofu",
        "quantity": 400,
        "category": "Proteins",
        "expiry_days": 5,
        "recipe": "Stir-fry, Curry, Smoothies, Soups"
    },
    
    # Pantry Items
    {
        "name": "Rice",
        "quantity": 2000,
        "category": "Pantry",
        "expiry_days": 180,
        "recipe": "Fried Rice, Risotto, Curries, Side dish"
    },
    {
        "name": "Pasta",
        "quantity": 500,
        "category": "Pantry",
        "expiry_days": 365,
        "recipe": "Carbonara, Marinara, Pasta Salad, Baked Pasta"
    },
    {
        "name": "Olive Oil",
        "quantity": 500,
        "category": "Pantry",
        "expiry_days": 365,
        "recipe": "Cooking, Salad dressing, Marinades"
    },
    {
        "name": "Garlic",
        "quantity": 100,
        "category": "Pantry",
        "expiry_days": 14,
        "recipe": "Cooking, Marinades, Sauces, All cuisines"
    },
    {
        "name": "Onions",
        "quantity": 1000,
        "category": "Pantry",
        "expiry_days": 30,
        "recipe": "Cooking, Soups, Stir-fry, Curries"
    },
    
    # Herbs & Spices
    {
        "name": "Basil",
        "quantity": 30,
        "category": "Herbs",
        "expiry_days": 5,
        "recipe": "Pasta, Pesto, Salads, Pizza"
    },
    {
        "name": "Cilantro",
        "quantity": 40,
        "category": "Herbs",
        "expiry_days": 7,
        "recipe": "Curries, Salsas, Asian dishes, Soups"
    },
    {
        "name": "Ginger",
        "quantity": 100,
        "category": "Herbs",
        "expiry_days": 21,
        "recipe": "Stir-fry, Teas, Curries, Baking"
    },
]

def populate_database():
    """Populate database with sample items"""
    if not DB_PATH.exists():
        print(f"❌ Database not found at {DB_PATH}")
        print("Please start the backend server first to initialize the database.")
        sys.exit(1)
    
    try:
        conn = sqlite3.connect(str(DB_PATH))
        cursor = conn.cursor()
        
        # Check if table has data
        cursor.execute("SELECT COUNT(*) FROM items")
        count = cursor.fetchone()[0]
        
        if count > 0:
            print(f"⚠️  Database already contains {count} items.")
            response = input("Do you want to clear and reload? (y/n): ")
            if response.lower() != 'y':
                print("Keeping existing data.")
                conn.close()
                return
            
            cursor.execute("DELETE FROM items")
            conn.commit()
            print("✅ Cleared existing items")
        
        # Get today's date for calculations
        today = datetime.now()
        
        # Insert sample items
        inserted = 0
        for item in SAMPLE_ITEMS:
            expiry_date = today + timedelta(days=item["expiry_days"])
            added_date = today
            
            cursor.execute('''
                INSERT INTO items (name, quantity, category, expiry_date, added_date)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                item["name"],
                item["quantity"],
                item["category"],
                expiry_date.strftime('%Y-%m-%d'),
                added_date.strftime('%Y-%m-%d')
            ))
            inserted += 1
        
        conn.commit()
        conn.close()
        
        print("\n" + "="*70)
        print("✅ SAMPLE DATA LOADED SUCCESSFULLY!")
        print("="*70)
        print(f"\n📦 Inserted {inserted} items into database\n")
        
        # Display summary
        categories = {}
        for item in SAMPLE_ITEMS:
            cat = item["category"]
            categories[cat] = categories.get(cat, 0) + 1
        
        print("📊 Items by Category:")
        for category, count in sorted(categories.items()):
            print(f"   • {category}: {count} items")
        
        print("\n🍽️  Recipe Ideas:")
        for item in SAMPLE_ITEMS[:5]:  # Show first 5
            print(f"   • {item['name']} → {item['recipe']}")
        print(f"   ... and {len(SAMPLE_ITEMS) - 5} more items with recipes\n")
        
        print("="*70)
        print("🌐 Open http://localhost:3000 to view your inventory!")
        print("="*70 + "\n")
        
    except sqlite3.OperationalError as e:
        print(f"❌ Database error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    print("\n🚀 Food Waste Minimization - Sample Data Loader")
    print("="*70 + "\n")
    populate_database()
