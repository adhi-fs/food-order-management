# Food Order Management System

A full-stack food ordering application built using **Django REST Framework** for the backend and **React + Vite** for the frontend.

The application allows users to browse menu items, add items to a cart, manage quantities, provide delivery details, place orders, and track order status.

---

## Features

### Customer Features

- Browse available menu items
- View food item images, descriptions, and prices
- Add items to cart
- Increase or decrease item quantities
- Remove items from cart
- View order summary and total price
- Enter customer and delivery information
- Place orders
- View order details
- Track order status

### Backend Features

- REST API built with Django REST Framework
- Menu item retrieval
- Order creation
- Order item management
- Order CRUD operations
- Customer and delivery information management
- Order status updates
- Input validation
- Order total calculation
- Search and filtering support
- Automated order status simulation
- Database transactions
- API testing

---

## Tech Stack

### Backend

- Python
- Django
- Django REST Framework
- SQLite
- Django ORM

### Frontend

- React
- Vite
- JavaScript
- Axios
- React Router
- CSS

### Testing

- Django REST Framework `APITestCase`
- React Testing Library
- Jest/Vitest

---

## Project Structure

```text
food-order-management/
│
├── backend/
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── orders/
│   │   ├── migrations/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── services.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   │
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/
│   │
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── setupTests.js
│   │   │
│   │   ├── pages/
│   │   │   ├── Menu.jsx
│   │   │   ├── Menu.test.jsx
│   │   │   ├── Cart.jsx
│   │   │   ├── Cart.test.jsx
│   │   │   ├── Checkout.jsx
│   │   │   └── OrderTracking.jsx
│   │   │
│   │   └── services/
│   │       └── api.js
│   │
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## Backend

The backend is responsible for handling the application's business logic and providing REST APIs to the React frontend.

### Backend Responsibilities

- Menu item retrieval
- Order creation
- Order CRUD operations
- Order item management
- Order total calculation
- Customer and delivery information
- Order status updates
- Input validation
- Search and filtering
- Automated order status simulation

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/menu/` | Retrieve all menu items |
| POST | `/api/orders/` | Create a new order |
| GET | `/api/orders/<id>/` | Retrieve order details |
| DELETE | `/api/orders/<id>/` | Delete an order |
| PATCH | `/api/orders/<id>/status/` | Update order status |

---

## Order Status

Orders can move through the following statuses:

```text
pending
   ↓
preparing
   ↓
out_for_delivery
   ↓
delivered
```

The backend contains a service that simulates automatic order status updates.

The status simulation runs in a background thread after an order is successfully created.

---

## Database Models

The application uses the following main models:

### MenuItem

Stores information about food items.

Example fields:

- Name
- Description
- Price
- Image

### Order

Stores customer and order information.

Example fields:

- Customer name
- Address
- Phone
- Status
- Created date

### OrderItem

Connects an order with menu items.

Example fields:

- Order
- Menu item
- Quantity
- Price

---

## Frontend

The frontend is built using React and provides the user interface for the food ordering system.

### Main Pages

#### Menu

Displays all available food items retrieved from the Django REST API.

Users can add menu items to their cart.

#### Cart

Allows users to:

- View selected items
- Increase quantity
- Decrease quantity
- Remove items
- View subtotal
- View total
- Proceed to checkout

#### Checkout

Allows users to enter:

- Customer name
- Delivery address
- Phone number

The selected cart items are converted into the order format expected by the backend.

#### Order Tracking

Displays the details and current status of a placed order.

---

## Frontend API Service

Axios is used to communicate with the Django REST API.

The API service provides functions such as:

```javascript
getMenu()
createOrder(orderData)
getOrder(orderId)
```

The base API URL is:

```text
http://127.0.0.1:8000/api
```

---

## Application Flow

The basic application flow is:

```text
User
  │
  ▼
React Frontend
  │
  ├── Browse Menu
  │
  ├── Add Items to Cart
  │
  ├── Manage Cart
  │
  └── Checkout
          │
          ▼
      Axios API Request
          │
          ▼
Django REST Framework
          │
          ▼
       Database
          │
          ▼
     Order Created
          │
          ▼
Order Status Simulation
          │
          ├── Preparing
          │
          ├── Out for Delivery
          │
          └── Delivered
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/adhi-fs/food-order-management.git
```

```bash
cd food-order-management
```

---

# Backend Setup

### 2. Navigate to Backend

```bash
cd backend
```

### 3. Create a Virtual Environment

Windows:

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available, install the required packages:

```bash
pip install django djangorestframework django-cors-headers
```

### 6. Apply Migrations

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

### 7. Start the Django Server

```bash
python manage.py runserver
```

The backend will run at:

```text
http://127.0.0.1:8000/
```

---

# Frontend Setup

### 8. Open a New Terminal

Keep the Django server running and open another terminal.

Navigate to the frontend:

```bash
cd frontend
```

### 9. Install Dependencies

```bash
npm install
```

### 10. Start the React Development Server

```bash
npm run dev
```

The frontend will normally run at:

```text
http://localhost:5173/
```

---

## Running the Application

Make sure both servers are running.

### Backend

```bash
cd backend
venv\Scripts\activate
python manage.py runserver
```

### Frontend

In another terminal:

```bash
cd frontend
npm run dev
```

Then open the frontend URL shown by Vite.

---

## Testing

### Backend Tests

From the `backend` directory:

```bash
python manage.py test
```

The backend tests cover:

- Menu retrieval
- Order creation
- Empty order validation
- Invalid menu item validation
- Order retrieval
- Order status update
- Invalid status validation
- Order deletion

### Frontend Tests

From the `frontend` directory:

```bash
npm test
```

Frontend tests cover important UI functionality such as:

- Menu rendering
- Cart functionality
- User interactions

---

## Example Order Request

A new order can be created using:

```json
{
  "customer_name": "Adhi",
  "address": "Kochi, Kerala",
  "phone": "9876543210",
  "items": [
    {
      "menu_item_id": 1,
      "quantity": 2
    }
  ]
}
```

---

## Example API Response

A successful order creation returns an HTTP `201 Created` response containing the created order and its items.

Example:

```json
{
  "id": 1,
  "customer_name": "Adhi",
  "address": "Kochi, Kerala",
  "phone": "9876543210",
  "status": "pending",
  "items": [
    {
      "menu_item_id": 1,
      "quantity": 2,
      "price": "249.00"
    }
  ]
}
```

---

## Error Handling

The application validates user input on both the frontend and backend.

Examples include:

- Missing customer name
- Missing address
- Missing phone number
- Empty cart
- Missing menu item
- Invalid menu item
- Invalid quantity
- Quantity less than or equal to zero
- Invalid order status
- Order not found

The backend returns appropriate HTTP status codes such as:

```text
200 OK
201 Created
400 Bad Request
404 Not Found
204 No Content
```

---

## Transaction Handling

Order creation uses Django's database transaction system.

```python
@transaction.atomic
```

This ensures that the order and its order items are created as one database transaction.

If an error occurs while creating the order items, the transaction can be rolled back instead of leaving an incomplete order in the database.

---

## Automated Order Status Simulation

After an order is successfully created, the backend starts the order status simulation:

```python
transaction.on_commit(
    lambda: simulate_order_status(order.id)
)
```

The status changes automatically over time:

```text
pending
   ↓
preparing
   ↓
out_for_delivery
   ↓
delivered
```

The simulation is implemented in `services.py`.

---

## Future Improvements

Possible future improvements include:

- User authentication
- User registration and login
- JWT authentication
- Payment gateway integration
- Restaurant/admin dashboard
- Real-time order tracking
- WebSocket-based status updates
- Order history
- Product categories
- Search functionality
- Pagination
- Image upload instead of image URLs
- Deployment using a production server
- PostgreSQL database
- Cloud image storage

---

## Author

**Adhithyan H**

B.Sc. Computer Science  
Calicut University

---

## License

This project is created for learning and development purposes.
