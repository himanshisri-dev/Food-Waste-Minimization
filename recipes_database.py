#!/usr/bin/env python3
"""
Interactive recipe database for Food Waste Minimization app.
This file contains recipe suggestions for common ingredients.
"""

RECIPES_DATABASE = {
    # Vegetables
    "Spinach": [
        "Spinach Pasta - Blend spinach into pasta dough",
        "Spinach Salad - Mix with cranberries and walnuts",
        "Green Smoothies - Blend with fruits and yogurt",
        "Spinach Soup - Creamy spinach with garlic"
    ],
    "Broccoli": [
        "Roasted Broccoli - Toss with olive oil and garlic",
        "Broccoli Cheese Soup - Creamy and comforting",
        "Stir-fry - With garlic, ginger, and soy sauce",
        "Broccoli Rice - Riced broccoli as low-carb option"
    ],
    "Tomatoes": [
        "Tomato Sauce - Slow-cooked marinara sauce",
        "Salsa - Fresh tomato and cilantro salsa",
        "Caprese Salad - With mozzarella and basil",
        "Tomato Soup - Creamy tomato bisque",
        "Shakshuka - Baked eggs in tomato sauce"
    ],
    "Carrots": [
        "Carrot Cake - Sweet and moist cake",
        "Roasted Carrots - With honey and thyme",
        "Stir-fry - With broccoli and sesame",
        "Carrot Soup - Creamy orange soup",
        "Carrot Juice - Fresh pressed juice"
    ],
    "Bell Peppers": [
        "Fajitas - With peppers, onions, and chicken",
        "Stir-fry - Mixed vegetable stir-fry",
        "Stuffed Peppers - With rice and meat",
        "Pepper Soup - Roasted pepper bisque",
        "Salads - Fresh in garden salads"
    ],
    
    # Fruits
    "Strawberries": [
        "Strawberry Jam - Homemade sweet jam",
        "Smoothies - Blended with yogurt",
        "Desserts - In tarts and shortcakes",
        "Fruit Salads - Fresh mixed berries",
        "Strawberry Sauce - For ice cream and pancakes"
    ],
    "Bananas": [
        "Banana Bread - Classic baked loaf",
        "Smoothies - With milk and honey",
        "Pancakes - Sliced on top",
        "Ice Cream - Blended banana nice cream",
        "Banana Pudding - Layered dessert"
    ],
    "Apples": [
        "Apple Pie - Baked fruit pie",
        "Applesauce - Homemade sauce",
        "Salads - Fresh sliced in salads",
        "Apple Crumble - Baked with oats",
        "Apple Juice - Fresh pressed"
    ],
    "Blueberries": [
        "Blueberry Muffins - Easy baked good",
        "Smoothies - High in antioxidants",
        "Pancakes - Topped with berries",
        "Blueberry Jam - Sweet preserve",
        "Blueberry Pie - Baked dessert"
    ],
    "Oranges": [
        "Orange Juice - Fresh squeezed",
        "Salads - Segments in salads",
        "Orange Sauce - For duck or pork",
        "Marmalade - Bitter-sweet spread",
        "Desserts - In cakes and mousses"
    ],
    
    # Dairy
    "Milk": [
        "Coffee - In lattes and cappuccinos",
        "Cereals - Breakfast staple",
        "Cooking - In sauces and soups",
        "Baking - In cakes and cookies",
        "Puddings - Creamy rice or tapioca"
    ],
    "Yogurt": [
        "Parfaits - Layered with granola",
        "Smoothies - Base for drinks",
        "Marinades - For tandoori dishes",
        "Sauces - For curries and grilled items",
        "Dips - Herb-seasoned dips"
    ],
    "Cheese": [
        "Pasta - In mac and cheese",
        "Sandwiches - Grilled cheese",
        "Pizzas - Melted on top",
        "Quesadillas - Filled with cheese",
        "Cheese Sauce - For vegetables"
    ],
    "Butter": [
        "Baking - In cookies and cakes",
        "Cooking - For sautéing",
        "Toast - Spread on bread",
        "Sauces - Butter sauce base",
        "Compound Butter - Herb-infused"
    ],
    "Eggs": [
        "Scrambled - Breakfast staple",
        "Omelets - Filled with vegetables",
        "Baking - Binding agent",
        "Pasta - In carbonara",
        "Egg Salad - Sandwich filling"
    ],
    
    # Proteins
    "Chicken Breast": [
        "Grilled Chicken - Simple and healthy",
        "Chicken Curry - Aromatic Indian dish",
        "Stir-fry - With vegetables",
        "Soups - In chicken noodle soup",
        "Salads - Shredded chicken salad"
    ],
    "Ground Beef": [
        "Burgers - Classic ground beef burgers",
        "Tacos - Seasoned meat filling",
        "Bolognese - Rich pasta sauce",
        "Meatballs - Italian or Swedish style",
        "Chili - Hearty bean chili"
    ],
    "Salmon": [
        "Baked Salmon - Simple oven-baked",
        "Salmon Pasta - With cream sauce",
        "Sushi - Fresh raw or cooked",
        "Salads - Smoked salmon salads",
        "Salmon Tartare - Raw preparation"
    ],
    "Tofu": [
        "Stir-fry - Crispy or silken",
        "Curry - In Thai curries",
        "Smoothies - Silken for drinks",
        "Soups - In miso soup",
        "Tofu Scramble - Breakfast option"
    ],
    
    # Pantry Items
    "Rice": [
        "Fried Rice - With vegetables",
        "Risotto - Creamy Italian rice",
        "Curries - Rice as base",
        "Rice Pudding - Dessert",
        "Sushi - Japanese preparation"
    ],
    "Pasta": [
        "Carbonara - Classic Roman pasta",
        "Marinara - With tomato sauce",
        "Pasta Salad - Cold salad",
        "Baked Pasta - Lasagna style",
        "Pasta Primavera - With vegetables"
    ],
    "Olive Oil": [
        "Cooking - For sautéing",
        "Salad Dressing - Vinaigrette base",
        "Marinades - For meats",
        "Bread Dipping - With herbs",
        "Finishing - Drizzle on dishes"
    ],
    "Garlic": [
        "Cooking - In all savory dishes",
        "Marinades - For meats",
        "Sauces - Aioli and others",
        "Roasted - As side dish",
        "Garlic Bread - Toast spread"
    ],
    "Onions": [
        "Cooking - Base for many dishes",
        "Soups - Caramelized onion soup",
        "Stir-fry - In Asian cooking",
        "Curries - Indian curries",
        "Roasted - As side dish"
    ],
    
    # Herbs & Spices
    "Basil": [
        "Pasta - In pesto sauce",
        "Pesto - With pine nuts",
        "Salads - Fresh basil salads",
        "Pizza - Topping on pizza",
        "Garnish - Fresh herb garnish"
    ],
    "Cilantro": [
        "Curries - Indian curry dishes",
        "Salsas - Fresh tomato salsa",
        "Asian Dishes - Thai and Vietnamese",
        "Soups - Fresh herb garnish",
        "Chutneys - Cilantro chutney"
    ],
    "Ginger": [
        "Stir-fry - Asian cooking",
        "Teas - Fresh ginger tea",
        "Curries - Indian spice",
        "Baking - In cookies and cakes",
        "Marinades - For meats"
    ],
}

def get_recipe_suggestions(ingredient_name):
    """Get recipe suggestions for an ingredient"""
    return RECIPES_DATABASE.get(ingredient_name, ["No specific recipes in database"])

def display_all_recipes():
    """Display all available recipes"""
    print("\n🍽️  RECIPE DATABASE - ALL RECIPES")
    print("="*70)
    
    for ingredient, recipes in sorted(RECIPES_DATABASE.items()):
        print(f"\n📌 {ingredient.upper()}")
        for i, recipe in enumerate(recipes, 1):
            print(f"   {i}. {recipe}")
    
    print("\n" + "="*70)

if __name__ == "__main__":
    display_all_recipes()
