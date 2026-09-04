# 🌱 FarmFusion - Direct Farm-to-Consumer Marketplace & AI Insights

FarmFusion is a modern Django-based agricultural web platform connecting Indian farmers and Farmer Producer Organizations (FPOs) directly with consumers and bulk buyers. It removes middleman cuts, provides real-time mandi benchmark prices, uses machine learning for demand and price forecasting, and facilitates direct sales with tracking logistics.

---

## 🚀 Key Features

1. **Dual Role User Authentication (`accounts`)**:
   - Separate experiences for **Farmers** (`FARMER`) and **Buyers** (`BUYER`).
   - Profile management with contact information and farm location.

2. **Farmer Experience (`farmers`)**:
   - **Dashboard**: Live metrics on listed products, total orders, sales revenue in ₹, and recent order history.
   - **Product Management**: List produce with categories, pricing, stock quantity, units, and images.
   - **Order Processing**: Real-time status update pipeline (`Pending`, `Confirmed`, `Shipped`, `Delivered`, `Cancelled`).
   - **Mandi Price Benchmarks**: Live rates across major agricultural commodities.
   - **AI Demand & Price Prediction**: ML-powered demand estimation, seasonal analysis, and suggested selling prices.

3. **Marketplace & Shopping (`marketplace`, `orders`)**:
   - Instant search and category filtering (`Vegetables`, `Fruits`, `Grains`, `Pulses`, `Spices`, `Organic`, `Dairy`).
   - Product detail views with farmer traceability.
   - Session-backed shopping cart.
   - Multi-item checkout with automatic stock deduction.
   - Order history and direct cold-chain logistics milestone tracker.

4. **AI Intelligence Engine (`ai_module`)**:
   - `prediction.py`: Scikit-learn Ridge regression model analyzing seasonality, supply levels, price elasticity, and mandi trends.
   - `recommendation.py`: Seasonal crop advisory (Kharif, Rabi, Zaid).

---

## 🛠️ Tech Stack

- **Backend**: Python 3.14+, Django 5/6
- **Database**: SQLite (built-in)
- **Machine Learning**: `scikit-learn`, `numpy`, `pandas`
- **UI / Styling**: Bootstrap 5, Modern Vanilla CSS with Outfit & Plus Jakarta Sans typography, Glassmorphism stat cards, and dynamic logistics timeline.

---

## ⚡ Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Apply Migrations
```bash
python manage.py makemigrations accounts farmers marketplace orders
python manage.py migrate
```

### 3. Seed Demo Data
Pre-populates sample farmers, buyers, products, benchmark prices, and sample orders:
```bash
python manage.py seed_data
```

### 4. Run Development Server
```bash
python manage.py runserver 127.0.0.1:8000
```
Open **http://127.0.0.1:8000/** in your browser.

---

## 🔑 Demo Accounts

| Role | Username | Password |
| :--- | :--- | :--- |
| **Farmer** | `farmer1` | `FarmerPass123!` |
| **Buyer** | `buyer1` | `BuyerPass123!` |
| **Admin** | `admin` | `AdminPass123!` |

---

## 🧪 Testing

Run the automated test suite:
```bash
python manage.py test
```
Or execute the end-to-end integration check:
```bash
python verify_endpoints.py
```
