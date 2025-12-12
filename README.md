# 🍽️ The Digital Waiter (SaaS Edition)

**A Modern Restaurant Billing System mimicking platforms like Petpooja/Swiggy.**

This project demonstrates a professional **Decoupled Architecture**. It consists of a robust **RESTful API Backend** (built with Django Rest Framework) and a **Single Page Application (SPA) Frontend** (built with HTML/JavaScript).

## 🏗️ Architecture

Unlike traditional websites that reload the page for every action, this app works like a mobile app:

1.  **Backend (The Engine):** Django serves raw JSON data via API endpoints.
2.  **Frontend (The Interface):** JavaScript fetches that data and builds the UI dynamically in the browser.

## 🚀 Features

* **Multi-Restaurant Support:** Manage multiple branches (e.g., Pizza Palace, Burger King) from one system.
* **Dynamic Menu:** Selecting a restaurant instantly loads its specific menu without a page reload.
* **Real-time Bill Calculation:** Orders are processed via API, with totals calculated securely on the server.
* **API-First Design:** Fully browsable API interface for developers and external integrations.

## 🛠️ Tech Stack

* **Backend:** Python, Django, Django REST Framework (DRF)
* **Frontend:** HTML5, Bootstrap 5, Vanilla JavaScript (Fetch API)
* **Database:** SQLite (Portable Relational DB)

## ⚙️ Installation & Setup (Windows)

Follow these steps to get the system running on your local machine.

### 1. Prerequisites
Ensure you have Python installed. You can check by running `python --version` in PowerShell.

### 2. Clone the Repository
```bash
git clone <YOUR_REPO_URL>
cd digital_waiter
```

### 3. Install Dependencies
We use `python -m pip` to ensure compatibility with your Windows environment.
```bash
python -m pip install django djangorestframework markdown django-filter
```

### 4. Setup the Database
Since the database file is excluded from Git for security, create it now:

```bash
# Create tables
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Admin User
You need this to access the backend management panel.
```bash
python manage.py createsuperuser
```

### 6. Run the Server
```bash
python manage.py runserver
```
*Access the app at: `http://127.0.0.1:8000/`*

## 🥗 Getting Started (Crucial Step!)

**When you first run the app, the menu will be empty.** You must add data via the API first.

1.  **Create a Restaurant:**
    * Go to: `http://127.0.0.1:8000/api/restaurants/`
    * Fill in the form (Name, Address, Phone) and click **POST**.
    * *Example: "Pizza Palace", "Main St", "555-0100"*

2.  **Add Menu Items:**
    * Go to: `http://127.0.0.1:8000/api/menu/`
    * Fill in the form (Name, Price, **Select the Restaurant**) and click **POST**.
    * *Example: "Pepperoni Pizza", "15.00", "Pizza Palace"*

3.  **Use the App:**
    * Go to the homepage: `http://127.0.0.1:8000/`
    * Select your restaurant from the dropdown and place an order!

## 🔌 API Documentation

Your backend exposes the following endpoints for external software (Mobile Apps, React, etc.):

| HTTP Method | Endpoint | Description |
| :--- | :--- | :--- |
| **GET / POST** | `/api/restaurants/` | List all restaurants or create a new one. |
| **GET / POST** | `/api/menu/` | List all food items or create a new one. |
| **GET** | `/api/menu/?restaurant=1` | **Filter:** Get menu items ONLY for restaurant ID 1. |
| **GET / POST** | `/api/orders/` | View order history or place a new order via JSON. |

## 💻 Developer Guide: Making Changes

Here is where the logic lives if you want to edit the project:

### 1. Changing the Database (`restaurant/models.py`)
Edit this file to add new tables or fields (e.g., adding a `category` to `MenuItem`).
* **Command:** After editing, always run `python manage.py makemigrations` and `python manage.py migrate`.

### 2. Changing the API Structure (`restaurant/serializers.py`)
Edit this to control what data is sent to the frontend (e.g., hiding the `created_at` timestamp).

### 3. Changing Business Logic (`restaurant/views.py`)
Edit the `ViewSet` classes to change how the server handles requests (e.g., adding a discount logic in `OrderViewSet`).

### 4. Changing the Look/UI (`restaurant/templates/restaurant/index.html`)
This is the Frontend. It contains the HTML layout and the JavaScript code that fetches data from the API.

---
