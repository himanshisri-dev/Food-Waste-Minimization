#!/usr/bin/env python3
"""
Sample script to populate database with test data
Run this after starting the backend to test with real data
"""

import requests
from datetime import date, timedelta
import json

API_BASE = 'http://localhost:8000/api'

# Sample items to add
SAMPLE_ITEMS = [
    {
        "name": "Milk",
        "quantity": 2,
        "category": "Dairy",
        "expiry_date": (date.today() + timedelta(days=1)).isoformat(),
        "added_date": date.today().isoformat()
    },
    {
        "name": "Spinach",
        "quantity": 1,
        "category": "Produce",
        "expiry_date": (date.today() + timedelta(days=2)).isoformat(),
        "added_date": date.today().isoformat()
    },
    {
        "name": "Bread",
        "quantity": 1,
        "category": "Bakery",
        "expiry_date": (date.today() + timedelta(days=3)).isoformat(),
        "added_date": date.today().isoformat()
    },
    {
        "name": "Chicken Breast",
        "quantity": 4,
        "category": "Meat",
        "expiry_date": (date.today() + timedelta(days=2)).isoformat(),
        "added_date": date.today().isoformat()
    },
    {
        "name": "Yogurt",
        "quantity": 2,
        "category": "Dairy",
        "expiry_date": (date.today() + timedelta(days=5)).isoformat(),
        "added_date": date.today().isoformat()
    },
    {
        "name": "Blueberries",
        "quantity": 2,
        "category": "Produce",
        "expiry_date": (date.today() + timedelta(days=4)).isoformat(),
        "added_date": date.today().isoformat()
    },
    {
        "name": "Ice Cream",
        "quantity": 1,
        "category": "Frozen",
        "expiry_date": (date.today() + timedelta(days=30)).isoformat(),
        "added_date": date.today().isoformat()
    },
    {
        "name": "Rice",
        "quantity": 5,
        "category": "Pantry",
        "expiry_date": (date.today() + timedelta(days=180)).isoformat(),
        "added_date": date.today().isoformat()
    },
    {
        "name": "Orange Juice",
        "quantity": 2,
        "category": "Beverages",
        "expiry_date": (date.today() + timedelta(days=6)).isoformat(),
        "added_date": date.today().isoformat()
    },
    {
        "name": "Tomatoes",
        "quantity": 3,
        "category": "Produce",
        "expiry_date": (date.today() + timedelta(days=3)).isoformat(),
        "added_date": date.today().isoformat()
    }
]

def populate_database():
    """Add sample items to database"""
    print("🌱 Populating database with sample items...\n")
    
    added = 0
    failed = 0
    
    for item in SAMPLE_ITEMS:
        try:
            response = requests.post(
                f'{API_BASE}/items',
                json=item,
                headers={'Content-Type': 'application/json'}
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"✓ Added: {item['name']} (expires: {item['expiry_date']})")
                added += 1
            else:
                print(f"✗ Failed to add {item['name']}: {response.status_code}")
                failed += 1
        except Exception as e:
            print(f"✗ Error adding {item['name']}: {str(e)}")
            failed += 1
    
    print(f"\n📊 Summary: {added} items added, {failed} failed")
    
    # Show stats
    try:
        response = requests.get(f'{API_BASE}/items')
        items = response.json()
        print(f"\n📦 Total items in database: {len(items)}")
        
        categories = {}
        for item in items:
            cat = item['category']
            categories[cat] = categories.get(cat, 0) + 1
        
        print("\n🏷️  Items by category:")
        for cat, count in sorted(categories.items()):
            print(f"   {cat}: {count}")
    except Exception as e:
        print(f"Error fetching stats: {str(e)}")

if __name__ == '__main__':
    print("=" * 50)
    print("Food Waste Minimization - Sample Data Loader")
    print("=" * 50)
    print("\nMake sure the backend is running on http://localhost:8000")
    print()
    
    try:
        # Check if API is available
        response = requests.get(f'{API_BASE}/../health', timeout=2)
        populate_database()
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API. Is the backend running?")
        print("\nTo start backend, run:")
        print("cd backend")
        print("python -m uvicorn app.main:app --reload")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
