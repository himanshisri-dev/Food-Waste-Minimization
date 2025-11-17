#!/usr/bin/env python3
"""
Populate database with example food items and recipes for demonstration
"""

import sqlite3
from pathlib import Path
from datetime import datetime, timedelta
import sys
import os

# Get the database path - works whether run directly or imported
try:
    DATABASE_PATH = Path(__file__).parent / "backend" / "data" / "items.db"
except NameError:
    DATABASE_PATH = Path(os.getcwd()) / "backend" / "data" / "items.db"

# Sample data with recipes
SAMPLE_ITEMS = [
    {
        "name": "Milk",
        "quantity": 1,
        "category": "Dairy",
        "days_until_expiry": 1,
        "recipes": ["Coffee", "Smoothie", "Cereal"]
    },
    {
        "name": "Spinach",
        "quantity": 1,
        "category": "Vegetables",
        "days_until_expiry": 2,
        "recipes": ["Spinach Salad", "Pasta Florentine", "Green Smoothie"]
    },
    {
        "name": "Bread",
        "quantity": 1,
        "category": "Bakery",
        "days_until_expiry": 3,
        "recipes": ["Sandwich", "Toast", "Bread Pudding"]
    },
    {
        "name": "Chicken Breast",
        "quantity": 500,
        "category": "Meat",
        "days_until_expiry": 2,
        "recipes": ["Grilled Chicken", "Chicken Stir Fry", "Chicken Salad"]
    },
    {
        "name": "Tomatoes",
        "quantity": 4,
        "category": "Vegetables",
        "days_until_expiry": 4,
        "recipes": ["Tomato Sauce", "Salsa", "Caprese Salad"]
    },
    {
        "name": "Cheese",
        "quantity": 250,
        "category": "Dairy",
        "days_until_expiry": 7,
        "recipes": ["Cheese Omelette", "Mac and Cheese", "Grilled Cheese"]
    },
    {
        "name": "Broccoli",
        "quantity": 1,
        "category": "Vegetables",
        "days_until_expiry": 5,
        "recipes": ["Broccoli Soup", "Stir Fry", "Roasted Broccoli"]
    },
    {
        "name": "Salmon",
        "quantity": 200,
        "category": "Fish",
        "days_until_expiry": 1,
        "recipes": ["Grilled Salmon", "Salmon Pasta", "Salmon Tacos"]
    },
    {
        "name": "Eggs",
        "quantity": 12,
        "category": "Dairy",
        "days_until_expiry": 10,
        "recipes": ["Omelette", "Scrambled Eggs", "Egg Fried Rice"]
    },
    {
        "name": "Apples",
        "quantity": 6,
        "category": "Fruits",
        "days_until_expiry": 8,
        "recipes": ["Apple Pie", "Apple Sauce", "Fruit Salad"]
    },
    {
        "name": "Bananas",
        "quantity": 3,
        "category": "Fruits",
        "days_until_expiry": 2,
        "recipes": ["Banana Bread", "Smoothie", "Banana Split"]
    },
    {
        "name": "Rice",
        "quantity": 1000,
        "category": "Grains",
        "days_until_expiry": 365,
        "recipes": ["Fried Rice", "Risotto", "Rice Bowl"]
    },
    {
        "name": "Yogurt",
        "quantity": 500,
        "category": "Dairy",
        "days_until_expiry": 5,
        "recipes": ["Greek Salad", "Parfait", "Smoothie"]
    },
    {
        "name": "Carrots",
        "quantity": 6,
        "category": "Vegetables",
        "days_until_expiry": 12,
        "recipes": ["Carrot Cake", "Stir Fry", "Soup"]
    },
    {
        "name": "Bell Peppers",
        "quantity": 3,
        "category": "Vegetables",
        "days_until_expiry": 6,
        "recipes": ["Fajitas", "Stuffed Peppers", "Stir Fry"]
    },
    {
        "name": "Onions",
        "quantity": 5,
        "category": "Vegetables",
        "days_until_expiry": 20,
        "recipes": ["French Onion Soup", "Caramelized Onions", "Stir Fry"]
    },
    {
        "name": "Garlic",
        "quantity": 1,
        "category": "Vegetables",
        "days_until_expiry": 30,
        "recipes": ["Garlic Bread", "Garlic Sauce", "Any Pasta"]
    },
    {
        "name": "Olive Oil",
        "quantity": 500,
        "category": "Oils",
        "days_until_expiry": 365,
        "recipes": ["Salad Dressing", "Cooking Oil", "Bread Dip"]
    },
    {
        "name": "Pasta",
        "quantity": 500,
        "category": "Grains",
        "days_until_expiry": 180,
        "recipes": ["Spaghetti", "Penne Arrabbiata", "Pasta Carbonara"]
    },
    {
        "name": "Strawberries",
        "quantity": 500,
        "category": "Fruits",
        "days_until_expiry": 3,
        "recipes": ["Strawberry Jam", "Fruit Salad", "Strawberry Shortcake"]
    },
]

def populate_database():
    """Add sample items to the database"""
    # Create directory if it doesn't exist
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    # Connect to database
    conn = sqlite3.connect(str(DATABASE_PATH))
    cursor = conn.cursor()
    
    # Initialize database with schema
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS items (
            item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            category TEXT NOT NULL,
            expiry_date TEXT NOT NULL,
            added_date TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE INDEX IF NOT EXISTS idx_expiry_date ON items(expiry_date)
    ''')
    
    # Check if data already exists
    cursor.execute('SELECT COUNT(*) FROM items')
    count = cursor.fetchone()[0]
    
    if count > 0:
        print(f"ℹ️  Database already has {count} items. Clearing old data...")
        cursor.execute('DELETE FROM items')
    
    # Get today's date
    today = datetime.now()
    added_date = today.strftime("%Y-%m-%d")
    
    # Insert sample items
    print("\n📦 Adding sample food items to database...\n")
    
    for i, item in enumerate(SAMPLE_ITEMS, 1):
        expiry_date = (today + timedelta(days=item["days_until_expiry"])).strftime("%Y-%m-%d")
        
        cursor.execute('''
            INSERT INTO items (name, quantity, category, expiry_date, added_date)
            VALUES (?, ?, ?, ?, ?)
        ''', (item["name"], item["quantity"], item["category"], expiry_date, added_date))
        
        # Format recipes nicely
        recipes_text = " | ".join(item["recipes"])
        days_left = item["days_until_expiry"]
        
        # Color code based on urgency
        if days_left <= 1:
            urgency = "🔴 URGENT"
        elif days_left <= 3:
            urgency = "🟡 SOON"
        else:
            urgency = "🟢 OK"
        
        print(f"{i:2d}. {item['name']:20s} | {urgency:15s} | Recipes: {recipes_text}")
    
    # Commit changes
    conn.commit()
    
    # Get final count
    cursor.execute('SELECT COUNT(*) FROM items')
    final_count = cursor.fetchone()[0]
    
    conn.close()
    
    print(f"\n✅ Successfully added {final_count} items to the database!")
    print(f"📍 Database location: {DATABASE_PATH}")
    print("\n📊 Summary by Category:")
    
    # Show summary by category
    conn = sqlite3.connect(str(DATABASE_PATH))
    cursor = conn.cursor()
    cursor.execute('''
        SELECT category, COUNT(*) as count 
        FROM items 
        GROUP BY category 
        ORDER BY count DESC
    ''')
    
    for category, count in cursor.fetchall():
        print(f"   • {category:20s}: {count:2d} items")
    
    conn.close()
    
    print("\n🎯 Next Steps:")
    print("   1. Open http://localhost:3000 in your browser")
    print("   2. Check the Dashboard to see all items")
    print("   3. View the Optimize page for recipe suggestions")
    print("   4. Items marked as URGENT (red) will need attention soon")
    print("\n")

if __name__ == "__main__":
    try:
        populate_database()
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)
