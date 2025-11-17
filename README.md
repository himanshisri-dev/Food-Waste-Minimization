# 🥬 Food Waste Minimization System

A smart food inventory management system that helps minimize food waste through intelligent expiry tracking, recipe recommendations, and automated notifications. Built with FastAPI backend and React frontend, featuring optimized algorithms for efficient food expiry management.

## 📋 Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Architecture](#architecture)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [Algorithms & Data Structures](#algorithms--data-structures)
- [Features in Detail](#features-in-detail)
- [Contributing](#contributing)

## ✨ Features

### Core Features
- **Smart Inventory Tracking**: Track food items with expiry dates, quantities, and categories
- **Expiry Priority Management**: Min-heap based algorithm for efficient expiry tracking
- **Recipe Recommendations**: AI-powered recipe suggestions based on expiring ingredients
- **Automated Notifications**: Background scheduler checks for expiring items every 2 minutes
- **Category Management**: Organize items by categories (Produce, Dairy, Bakery, Meat, etc.)
- **Statistics Dashboard**: View total items, expiring soon, and expired items
- **Optimization Tools**: Get next item to use, category priorities, and expiry summaries

### User Interface Features
- **Modern Material Design**: Clean UI with Material Icons throughout
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Real-time Updates**: Live data synchronization between frontend and backend
- **Interactive Modals**: Smooth modal dialogs for adding/editing items and recipes
- **Category Cards**: Click category cards to view all items in that category
- **Recipe Details**: Expandable recipe cards with full ingredient lists and instructions

## 🛠 Technology Stack

### Backend
- **Framework**: FastAPI 0.109.0
- **Server**: Uvicorn 0.27.0
- **Database**: SQLite with SQLAlchemy 2.0.25
- **Scheduler**: APScheduler 3.10.4 (for background notifications)
- **Validation**: Pydantic 2.12.4
- **Python**: 3.13+ (with venv support)

### Frontend
- **Framework**: React 18.2.0
- **Build Tool**: Vite 5.0.8
- **HTTP Client**: Axios 1.6.2
- **UI Components**: React Select 5.10.2
- **Icons**: Material Icons (Google Fonts)
- **Styling**: Custom CSS with CSS Variables

## 🏗 Architecture

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React)                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │  Dashboard   │  │ OptimizePage │  │  Components  │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│         │                  │                  │              │
│         └──────────────────┼──────────────────┘            │
│                            │                                │
│                    ┌───────▼────────┐                       │
│                    │   API Service   │                       │
│                    │    (Axios)     │                       │
│                    └───────┬────────┘                       │
└────────────────────────────┼───────────────────────────────┘
                              │ HTTP/REST
┌─────────────────────────────▼───────────────────────────────┐
│                  Backend (FastAPI)                          │
│  ┌────────────────────────────────────────────────────┐    │
│  │              API Routes Layer                       │    │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐          │    │
│  │  │  Items   │ │ Optimize │ │ Recipes  │          │    │
│  │  └──────────┘ └──────────┘ └──────────┘          │    │
│  └────────────────────────────────────────────────────┘    │
│                            │                                │
│  ┌─────────────────────────▼────────────────────────────┐  │
│  │            Service Layer                              │  │
│  │  ┌──────────────┐ ┌──────────────┐ ┌─────────────┐ │  │
│  │  │ ExpiryService│ │RecipeService │ │Notification │ │  │
│  │  └──────────────┘ └──────────────┘ └─────────────┘ │  │
│  └─────────────────────────────────────────────────────┘  │
│                            │                                │
│  ┌─────────────────────────▼────────────────────────────┐  │
│  │         Data Structures & Algorithms                 │  │
│  │  ┌──────────────┐ ┌──────────────┐                 │  │
│  │  │  Min-Heap    │ │ Binary Search│                 │  │
│  │  │  Manager     │ │  Algorithm   │                 │  │
│  │  └──────────────┘ └──────────────┘                 │  │
│  └─────────────────────────────────────────────────────┘  │
│                            │                                │
│  ┌─────────────────────────▼────────────────────────────┐  │
│  │              Database Layer (SQLite)                  │  │
│  │         ┌──────────────────────────┐                 │  │
│  │         │   items.db               │                 │  │
│  │         │   recipes.json           │                 │  │
│  │         └──────────────────────────┘                 │  │
│  └─────────────────────────────────────────────────────┘  │
│                            │                                │
│  ┌─────────────────────────▼────────────────────────────┐  │
│  │         Background Scheduler (APScheduler)           │  │
│  │         Checks for expiring items every 2 min       │  │
│  └─────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────┘
```

### Component Architecture

#### Backend Components

1. **API Routes** (`app/routers/`)
   - `items.py`: CRUD operations for food items
   - `optimize.py`: Optimization endpoints (next-to-use, categories)
   - `notifications.py`: Notification management
   - `recipes.py`: Recipe recommendations and management

2. **Services** (`app/services/`)
   - `expiry_service.py`: Expiry date calculations and sorting
   - `heap_manager.py`: Min-heap implementation for expiry priority
   - `recipe_service.py`: Recipe recommendation algorithm
   - `notification_service.py`: Notification generation

3. **Data Structures** (`app/services/heap_manager.py`)
   - `ExpiryMinHeap`: Min-heap for global expiry tracking
   - `CategoryExpiryManager`: Category-wise heap management

4. **Database** (`app/db.py`)
   - SQLite database with indexed expiry_date column
   - Connection pooling and query optimization

#### Frontend Components

1. **Pages** (`src/pages/`)
   - `Dashboard.jsx`: Main inventory management page
   - `OptimizePage.jsx`: Recipe recommendations and optimization

2. **Components** (`src/components/`)
   - `ItemTable.jsx`: Display items in table format
   - `ItemForm.jsx`: Add/Edit item modal
   - `RecipeRecommendations.jsx`: Recipe cards with expandable details
   - `NotificationModal.jsx`: Notification display modal
   - `AddRecipe.jsx`: Add new recipe modal
   - `Statistics.jsx`: Statistics cards
   - `Categories.jsx`: Category sidebar
   - `Header.jsx`: Page header component
   - `Alert.jsx`: Alert/notification component

3. **Hooks** (`src/hooks/`)
   - `useItems.js`: Items state management
   - `useNotifications.js`: Notifications state management

4. **Services** (`src/services/`)
   - `api.js`: API client with Axios

## 📦 Installation

### Prerequisites
- Python 3.13+ (or Python 3.9+)
- Node.js 18+ and npm
- Git

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python3 -m venv venv
   ```

3. **Activate virtual environment**:
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```

4. **Install dependencies**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

   **Note**: If you encounter issues with pydantic-core on Python 3.13, install a newer version:
   ```bash
   pip install "pydantic>=2.9.0"
   pip install fastapi==0.109.0 uvicorn==0.27.0 SQLAlchemy==2.0.25 python-multipart==0.0.6 APScheduler==3.10.4
   ```

5. **Initialize database** (optional - auto-creates on first run):
   ```bash
   python -c "from app.db import init_db; init_db()"
   ```

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

   If you encounter issues, clean and reinstall:
   ```bash
   rm -rf node_modules package-lock.json
   npm cache clean --force
   npm install
   ```

## 🚀 Running the Application

### Start Backend Server

1. **Activate virtual environment** (if not already activated):
   ```bash
   cd backend
   source venv/bin/activate  # macOS/Linux
   # or
   venv\Scripts\activate  # Windows
   ```

2. **Run the server**:
   ```bash
   python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

   The backend will be available at:
   - API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

### Start Frontend Development Server

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Start development server**:
   ```bash
   npm run dev
   ```

   The frontend will be available at:
   - http://localhost:3000 (or next available port)

### Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **API Docs (ReDoc)**: http://localhost:8000/redoc

## 📚 API Documentation

### Base URL
```
http://localhost:8000/api
```

### Endpoints

#### Items API (`/api/items`)

- `GET /api/items` - Get all items (sorted by expiry)
  - Query params: `sort_by_expiry` (boolean, default: true)
  
- `GET /api/items/{item_id}` - Get item by ID

- `POST /api/items` - Create new item
  ```json
  {
    "name": "Milk",
    "quantity": 2,
    "category": "Dairy",
    "expiry_date": "2025-11-20",
    "added_date": "2025-11-15"
  }
  ```

- `PUT /api/items/{item_id}` - Update item

- `DELETE /api/items/{item_id}` - Delete item

- `GET /api/items/soon` - Get items expiring soon
  - Query params: `days` (int, default: 2)

#### Optimization API (`/api/optimize`)

- `GET /api/optimize/next-to-use` - Get next item to consume (earliest expiry)
  - Uses min-heap for O(1) retrieval

- `GET /api/optimize/categories` - Get category-wise priorities

- `GET /api/optimize/expired` - Get all expired items

- `GET /api/optimize/expiring-soon` - Get items expiring soon
  - Query params: `days` (int, default: 2)

#### Recipes API (`/api/recipes`)

- `GET /api/recipes/recommended` - Get recommended recipes
  - Query params: `limit` (int, default: 10, max: 50)

- `GET /api/recipes/expiring` - Get recipes for expiring ingredients
  - Query params: `days_threshold` (int), `limit` (int)

- `GET /api/recipes/detail/{recipe_id}` - Get recipe details

- `GET /api/recipes/urgency-summary` - Get recipes by urgency level

- `POST /api/recipes` - Add new recipe
  ```json
  {
    "name": "Pasta Carbonara",
    "ingredients": [
      {"name": "Pasta", "quantity": 1, "unit": "box"},
      {"name": "Eggs", "quantity": 4, "unit": "pieces"}
    ],
    "instructions": "Cook pasta...",
    "prep_time": 20,
    "servings": 4,
    "difficulty": "Medium"
  }
  ```

#### Notifications API (`/api/notifications`)

- `GET /api/notifications/today` - Get today's notifications

- `GET /api/notifications/soon` - Get notifications for items expiring soon
  - Query params: `days` (int, default: 2)

- `GET /api/notifications/check` - Check for notifications

### Example API Calls

```bash
# Get all items
curl http://localhost:8000/api/items

# Get next item to use
curl http://localhost:8000/api/optimize/next-to-use

# Get recommended recipes
curl http://localhost:8000/api/recipes/recommended?limit=5

# Add new item
curl -X POST http://localhost:8000/api/items \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Bananas",
    "quantity": 6,
    "category": "Produce",
    "expiry_date": "2025-11-18",
    "added_date": "2025-11-15"
  }'
```

## 📁 Project Structure

```
Food-Waste-Minimization/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI application entry point
│   │   ├── db.py                   # Database connection and initialization
│   │   ├── models.py               # Data models (Item)
│   │   ├── schemas.py              # Pydantic schemas for validation
│   │   ├── recipes_db.py           # Recipe database operations
│   │   ├── recipes.json            # Recipe data storage
│   │   ├── routers/                # API route handlers
│   │   │   ├── items.py           # Item CRUD operations
│   │   │   ├── optimize.py        # Optimization endpoints
│   │   │   ├── notifications.py   # Notification endpoints
│   │   │   └── recipes.py         # Recipe endpoints
│   │   ├── services/               # Business logic layer
│   │   │   ├── expiry_service.py  # Expiry date calculations
│   │   │   ├── heap_manager.py    # Min-heap implementation
│   │   │   ├── recipe_service.py  # Recipe recommendation logic
│   │   │   └── notification_service.py  # Notification generation
│   │   └── utils/                  # Utility functions
│   │       └── date_utils.py      # Date manipulation utilities
│   ├── data/
│   │   └── items.db                # SQLite database
│   ├── requirements.txt            # Python dependencies
│   └── venv/                       # Virtual environment (gitignored)
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx                # Main app component with routing
│   │   ├── main.jsx               # React entry point
│   │   ├── components/            # React components
│   │   │   ├── AddRecipe.jsx
│   │   │   ├── Alert.jsx
│   │   │   ├── Categories.jsx
│   │   │   ├── Header.jsx
│   │   │   ├── ItemForm.jsx
│   │   │   ├── ItemTable.jsx
│   │   │   ├── NotificationModal.jsx
│   │   │   ├── RecipeRecommendations.jsx
│   │   │   └── Statistics.jsx
│   │   ├── pages/                # Page components
│   │   │   ├── Dashboard.jsx
│   │   │   └── OptimizePage.jsx
│   │   ├── hooks/                # Custom React hooks
│   │   │   ├── useItems.js
│   │   │   └── useNotifications.js
│   │   ├── services/             # API service layer
│   │   │   └── api.js
│   │   └── styles/               # CSS styles
│   │       └── index.css
│   ├── index.html                # HTML template
│   ├── package.json              # Node.js dependencies
│   ├── vite.config.js            # Vite configuration
│   └── node_modules/             # Node modules (gitignored)
│
├── populate_database.py          # Database population script
├── populate_sample_data.py       # Sample data script
├── recipes_database.py           # Recipe database setup
├── sample_data.py                # Sample data generator
└── README.md                     # This file
```

## 🧮 Algorithms & Data Structures

### Min-Heap for Expiry Priority

The system uses a **min-heap** data structure to efficiently track items by expiry date.

**Implementation**: `backend/app/services/heap_manager.py`

```python
class ExpiryMinHeap:
    """Min-Heap for O(log n) insertion and O(1) peek operations"""
    
    def add_item(self, item_id, expiry_date, item_data):
        # O(log n) - Insert item into heap
        expiry_ts = date.fromisoformat(expiry_date).toordinal()
        heapq.heappush(self.heap, (expiry_ts, item_id, item_data))
    
    def peek_next(self):
        # O(1) - View earliest expiring item without removing
        return self.heap[0] if self.heap else None
```

**Time Complexities**:
- Insertion: O(log n)
- Peek earliest: O(1)
- Remove earliest: O(log n)

**Use Cases**:
- Finding next item to use (earliest expiry)
- Category-wise expiry tracking
- Priority queue for notifications

### Binary Search for Expiry Queries

**Implementation**: `backend/app/services/expiry_service.py`

The system uses binary search (`bisect` module) for efficient range queries on sorted expiry dates.

```python
def get_items_expiring_soon(days: int = 2):
    """
    Get items expiring in next X days using binary search
    O(log n) for search + O(k) for results where k = matching items
    """
    # Sort items by expiry date
    # Use bisect_left and bisect_right for range queries
```

**Time Complexities**:
- Search: O(log n)
- Range query: O(log n + k) where k = number of results

**Use Cases**:
- Finding items expiring within a date range
- Filtering expired items
- Expiry-based filtering

### Recipe Recommendation Algorithm

**Implementation**: `backend/app/services/recipe_service.py`

The recipe recommendation system uses a **weighted scoring algorithm**:

1. **Ingredient Matching**: Check which recipe ingredients are available
2. **Urgency Scoring**: Calculate urgency based on expiry dates
   - Expired: 100 points
   - Expires tomorrow: 90 points
   - Expires in 2-3 days: 75 points
   - Expires within a week: 50 points
   - Fresh: 20 points
3. **Weighted Calculation**: Combine ingredient availability and urgency
4. **Sorting**: Sort recipes by weighted score (highest first)

**Formula**:
```
Weighted Score = (matched_ingredients / total_ingredients) * 100 + urgency_score
```

**Time Complexity**: O(n * m) where n = recipes, m = ingredients per recipe

## 🎯 Features in Detail

### 1. Smart Inventory Management

- **Add Items**: Track food items with name, quantity, category, and expiry date
- **Edit Items**: Update item details anytime
- **Delete Items**: Remove items when consumed or discarded
- **Category Organization**: Organize items by categories (Produce, Dairy, Bakery, etc.)
- **Expiry Sorting**: Automatic sorting by expiry date (earliest first)

### 2. Expiry Priority System

- **Next Item to Use**: Instantly see which item expires earliest
- **Category Priorities**: View next-to-expire items by category
- **Expiry Status**: Visual indicators for expired, expiring today, expiring soon, and fresh items
- **Days Left Calculation**: Automatic calculation of days until expiry

### 3. Recipe Recommendations

- **Ingredient Matching**: Recipes matched based on available ingredients
- **Urgency-Based Sorting**: Recipes prioritized by ingredient expiry urgency
- **Recipe Details**: Full ingredient lists, instructions, prep time, servings, difficulty
- **Missing Ingredients**: Clear indication of what's needed vs. what's available
- **Expiring Ingredients Highlight**: Special highlighting for recipes using expiring ingredients

### 4. Notification System

- **Automated Checks**: Background scheduler checks for expiring items every 2 minutes
- **Smart Intervals**: Notifications shown at 5-minute intervals (not every check)
- **First Visit**: Notification shown on first visit if items are expiring
- **Notification Badge**: Visual indicator in navbar when notifications are available
- **Modal Display**: Clean modal interface for viewing notifications

### 5. Statistics Dashboard

- **Total Items**: Count of all tracked items
- **Expiring Soon**: Items expiring within 2 days
- **Expired Items**: Count of expired items
- **Real-time Updates**: Statistics update automatically as items change

### 6. User Interface

- **Material Design**: Consistent Material Icons throughout
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Smooth Animations**: Fade-in, slide-up animations for modals
- **Interactive Elements**: Hover effects, clickable cards, expandable sections
- **Color-Coded Status**: Visual status indicators with color coding
- **Accessible**: Keyboard navigation and screen reader friendly

## 🔧 Configuration

### Backend Configuration

The backend uses environment variables (with defaults):

- `API_HOST`: Server host (default: `0.0.0.0`)
- `API_PORT`: Server port (default: `8000`)
- `DATABASE_PATH`: Path to SQLite database (default: `data/items.db`)

### Frontend Configuration

The frontend uses Vite environment variables:

- `VITE_API_BASE`: Backend API base URL (default: `http://localhost:8000/api`)

Configure in `frontend/vite.config.js` or `.env` file:

```env
VITE_API_BASE=http://localhost:8000/api
```

## 🧪 Testing

### Backend Testing

```bash
cd backend
source venv/bin/activate
python -m pytest  # If tests are added
```

### Frontend Testing

```bash
cd frontend
npm run lint      # Lint code
npm run build     # Build for production
```

## 🐛 Troubleshooting

### Backend Issues

**Issue**: `pydantic-core` build fails on Python 3.13
- **Solution**: Install newer pydantic version:
  ```bash
  pip install "pydantic>=2.9.0"
  ```

**Issue**: Database locked error
- **Solution**: Ensure only one instance of the backend is running

**Issue**: Port 8000 already in use
- **Solution**: Change port in uvicorn command:
  ```bash
  python -m uvicorn app.main:app --port 8001
  ```

### Frontend Issues

**Issue**: npm install fails
- **Solution**: Clean install:
  ```bash
  rm -rf node_modules package-lock.json
  npm cache clean --force
  npm install
  ```

**Issue**: Port 3000 already in use
- **Solution**: Vite will automatically use next available port (3001, 3002, etc.)

**Issue**: CORS errors
- **Solution**: Ensure backend CORS middleware allows your frontend origin

## 📝 Development Notes

### Adding New Features

1. **Backend**: Add routes in `app/routers/`, services in `app/services/`
2. **Frontend**: Add components in `src/components/`, pages in `src/pages/`
3. **API Integration**: Update `src/services/api.js` for new endpoints

### Database Schema

```sql
CREATE TABLE items (
    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    category TEXT NOT NULL,
    expiry_date TEXT NOT NULL,
    added_date TEXT NOT NULL
);

CREATE INDEX idx_expiry_date ON items(expiry_date);
```

### Notification Schedule

- **Check Interval**: Every 2 minutes
- **Display Interval**: Every 5 minutes (to avoid spam)
- **First Visit**: Always shown if items are expiring

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Style

- **Backend**: Follow PEP 8 Python style guide
- **Frontend**: Use ESLint configuration
- **Commits**: Use descriptive commit messages

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Material Icons by Google
- FastAPI for the excellent web framework
- React team for the amazing UI library
- All contributors and users of this project

## 📞 Support

For issues, questions, or contributions, please open an issue on the GitHub repository.

---

**Built with ❤️ to help minimize food waste and promote sustainable living**

#   F o o d - W a s t e - M i n i m i z a t i o n  
 