
# Food Order Management System
A full-stack food ordering application built with Django REST Framework and React/Vite.
The project provides a complete food ordering workflow including menu browsing, cart management, order placement, checkout, and order status tracking.
The backend provides REST APIs for menu retrieval, order management, validation, status updates, search, filtering, ordering, pagination, and automated testing.
The frontend provides a responsive user interface for interacting with the food ordering system.
---
# Project Requirements
The application is designed according to the Full Stack Developer assessment requirements.
The project provides:
- REST API for menu retrieval
- Food/menu item management
- Order placement
- Order CRUD operations
- Order item and quantity management
- Delivery/customer details
- Automatic order total calculation
- Order status updates
- Search, filtering, ordering, and pagination
- Input validation
- Edge-case handling
- Automated API tests
- React/Vite frontend
- Cart management
- Checkout workflow
- Order tracking
- Responsive user interface
Order status progression is simulated through the backend and displayed through the frontend order tracking page.
---
# Tech Stack
## Backend
- Python
- Django
- Django REST Framework
- Django Filter
- django-cors-headers
- Pillow
- SQLite (development)
- Postman (API testing)
## Frontend
- React
- Vite
- React Router
- Axios
- Vitest
- React Testing Library
- JavaScript
- CSS
---
# Project Structure
```text
food-order-management/
│
├── backend/
│   │
│   ├── manage.py
│   ├── requirements.txt
│   ├── db.sqlite3
│   │
│   ├── config/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   └── orders/
│       ├── admin.py
│       ├── apps.py
│       ├── models.py
│       ├── serializers.py
│       ├── tests.py
│       ├── urls.py
│       ├── views.py
│       └── migrations/
│
├── frontend/
│   │
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   │
│   └── src/
│       ├── App.jsx
│       ├── main.jsx
│       ├── setupTests.js
│       │
│       ├── pages/
│       │   ├── Menu.jsx
│       │   ├── Menu.test.jsx
│       │   ├── Cart.jsx
│       │   ├── Cart.test.jsx
│       │   ├── Checkout.jsx
│       │   └── OrderTracking.jsx
│       │
│       └── services/
│           └── api.js
│
└── README.md

⸻

Backend

The backend is responsible for:

* Menu item retrieval
* Order creation
* Order CRUD operations
* Order item management
* Order total calculation
* Customer and delivery information
* Order status updates
* Validation
* Search and filtering
* Pagination

The frontend communicates with the backend using REST APIs.

⸻

Data Models

FoodItem

Field	Description
id	Unique food item ID
name	Food name
description	Food description
price	Current food price
image	Food image
is_available	Whether the item can be ordered
created_at	Creation timestamp
updated_at	Last update timestamp

Order

Field	Description
id	Unique order ID
customer_name	Customer name
address	Delivery address
phone	Customer phone number
status	Current order status
total_amount	Calculated order total
created_at	Creation timestamp
updated_at	Last update timestamp

OrderItem

Field	Description
id	Unique order item ID
order	Related order
food_item	Ordered food item
quantity	Ordered quantity
price	Price captured when ordered
subtotal	Price × quantity

The order item stores the price at the time of purchase so that later menu-price changes do not alter historical orders.

⸻

Order Statuses

Orders use the following statuses:

ORDER_RECEIVED
PREPARING
OUT_FOR_DELIVERY
DELIVERED
CANCELLED

Example status flow:

ORDER_RECEIVED
       ↓
PREPARING
       ↓
OUT_FOR_DELIVERY
       ↓
DELIVERED

The frontend displays the current status using the order tracking page.

⸻

Backend Installation

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/food-order-management.git
cd food-order-management

2. Create a virtual environment

Windows

cd backend
python -m venv venv
venv\Scripts\activate

macOS/Linux

cd backend
python3 -m venv venv
source venv/bin/activate

3. Install dependencies

python -m pip install -r requirements.txt

4. Apply migrations

python manage.py migrate

5. Create an admin user

python manage.py createsuperuser

6. Start the backend server

python manage.py runserver

The API will be available at:

http://127.0.0.1:8000/

⸻

Admin Panel

Open:

http://127.0.0.1:8000/admin/

Use the superuser credentials created with:

python manage.py createsuperuser

Food items can be created and managed from the Django admin panel.

⸻

API Endpoints

Base URL:

http://127.0.0.1:8000/api

Menu

Method	Endpoint	Description
GET	/api/menu/	List available food items
GET	/api/menu/{id}/	Retrieve a food item

Orders

Method	Endpoint	Description
GET	/api/orders/	List orders
POST	/api/orders/	Create an order
GET	/api/orders/{id}/	Retrieve an order
PUT	/api/orders/{id}/	Update an order
PATCH	/api/orders/{id}/	Partially update an order
DELETE	/api/orders/{id}/	Delete an order
PATCH	/api/orders/{id}/status/	Update order status

⸻

Create an Order

Request:

POST /api/orders/
Content-Type: application/json
{
    "customer_name": "John",
    "address": "12 Main Street, Kochi",
    "phone": "9876543210",
    "items": [
        {
            "food_item": 1,
            "quantity": 2
        },
        {
            "food_item": 2,
            "quantity": 1
        }
    ]
}

The frontend does not send the price or total amount.

The backend retrieves the current food price from the database and calculates:

subtotal = price × quantity
total_amount = sum of all subtotals

Example response:

{
    "id": 1,
    "customer_name": "John",
    "address": "12 Main Street, Kochi",
    "phone": "9876543210",
    "status": "ORDER_RECEIVED",
    "total_amount": "500.00",
    "items": [
        {
            "id": 1,
            "food_item": 1,
            "name": "Pizza",
            "quantity": 2,
            "price": "200.00",
            "subtotal": "400.00"
        },
        {
            "id": 2,
            "food_item": 2,
            "name": "Burger",
            "quantity": 1,
            "price": "100.00",
            "subtotal": "100.00"
        }
    ]
}

⸻

Update Order Status

PATCH /api/orders/1/status/
Content-Type: application/json

Request:

{
    "status": "PREPARING"
}

The order can then progress through:

ORDER_RECEIVED
       ↓
PREPARING
       ↓
OUT_FOR_DELIVERY
       ↓
DELIVERED

Invalid statuses are rejected by the API.

⸻

Search, Filtering and Ordering

Search menu

GET /api/menu/?search=pizza

Search orders

GET /api/orders/?search=John

Filter orders by status

GET /api/orders/?status=PREPARING

Order menu by price

GET /api/menu/?ordering=price

Descending price:

GET /api/menu/?ordering=-price

Order by total amount

GET /api/orders/?ordering=-total_amount

⸻

Pagination

The API uses DRF page-number pagination.

Example:

GET /api/menu/?page=2

⸻

Validation

The backend validates:

* Customer name cannot be empty.
* Address cannot be empty.
* Phone number must contain valid digits.
* Phone number length must be between 10 and 15 characters.
* At least one order item is required.
* Quantity must be greater than zero.
* Food item must exist.
* Unavailable food items cannot be ordered.
* Duplicate food items are rejected.
* Invalid order statuses are rejected.
* Order totals are calculated by the backend.

⸻

Frontend

The React frontend provides the customer-facing food ordering interface.

Menu

The menu page:

* Retrieves food items from the Django REST API.
* Displays available food items.
* Displays food images and details.
* Allows users to add food items to the cart.

Cart

The cart page provides:

* Added food items
* Quantity controls
* Item removal
* Automatic cart total calculation
* Checkout navigation

The navigation bar also displays the current number of items in the cart.

Checkout

The checkout page collects:

* Customer name
* Delivery address
* Phone number

The frontend sends the order information to the Django REST API.

The backend calculates the final order total.

Order Tracking

After placing an order, the user is taken to the order tracking page.

The tracking page displays:

Order Received
      ↓
Preparing
      ↓
Out for Delivery
      ↓
Delivered

The current order status is retrieved from the backend.

The frontend polls the backend periodically to detect status changes and update the tracking interface.

⸻

Frontend Setup

Open a new terminal from the project root:

cd frontend

Install dependencies:

npm install

Create a .env file:

VITE_API_URL=http://127.0.0.1:8000/api

Start the development server:

npm run dev

The frontend will normally be available at:

http://localhost:5173

⸻

Frontend API Integration

The frontend communicates with the backend using Axios.

The API base URL is configured through:

VITE_API_URL=http://127.0.0.1:8000/api

The frontend uses the following API operations:

GET    /menu/
POST   /orders/
GET    /orders/{id}/

⸻

Testing

Backend Tests

Run the complete backend test suite:

cd backend
python manage.py test

The test suite covers:

* Menu listing
* Menu item retrieval
* Order creation
* Order listing
* Order retrieval
* Order update
* Order deletion
* Empty order validation
* Invalid quantity
* Invalid phone number
* Unavailable food items
* Order status updates
* Invalid order status

Frontend Tests

Frontend tests use Vitest and React Testing Library.

Run:

cd frontend
npm test -- --run

The frontend test suite covers the menu and cart functionality.

⸻

Production Build

To create a production build of the React application:

cd frontend
npm run build

The production files are generated in:

frontend/dist/

⸻

Postman

A Postman collection is included with the backend project:

postman/Order_Management_API.postman_collection.json

Import the collection into Postman and set:

base_url = http://127.0.0.1:8000

The collection contains requests for:

* Menu APIs
* Order CRUD
* Order status updates
* Search
* Filtering
* Ordering
* Validation scenarios

⸻

CORS

The backend is configured to allow the Vite development server:

http://localhost:5173

This allows the React/Vite frontend to communicate with the Django REST API during development.

⸻

Complete Application Flow

             MENU
              │
              ↓
        Select Food Items
              │
              ↓
             CART
              │
       ┌──────┴──────┐
       │             │
  Add/Remove     Quantity
       │             │
       └──────┬──────┘
              ↓
           CHECKOUT
              │
              ↓
        Customer Details
              │
              ↓
        Create Order API
              │
              ↓
        ORDER RECEIVED
              │
              ↓
          PREPARING
              │
              ↓
       OUT FOR DELIVERY
              │
              ↓
          DELIVERED

⸻

Development Notes

SQLite is used for local development.

For production deployment, a production database such as PostgreSQL should be configured, along with:

* Production environment variables
* Secure CORS settings
* Secure allowed hosts
* Static/media handling
* Production WSGI/ASGI server
* Production database configuration

The frontend API URL is configured through the environment variable:

VITE_API_URL

⸻

Assessment Deliverables

The assessment requires:

* Public GitHub repository
* Hosted application
* Loom walkthrough video

This repository contains both the Django REST API backend and React/Vite frontend required for the food ordering application.

⸻

Future Improvements

Potential extensions include:

* User authentication
* Customer-specific order history
* Role-based access for restaurant/admin users
* WebSocket-based real-time order tracking
* PostgreSQL for production
* API documentation with Swagger/OpenAPI
* Docker support
* CI/CD pipeline
* Production deployment
* Payment gateway integration
* Persistent customer cart
* Restaurant/vendor management

⸻

Author

Adhithyan H
