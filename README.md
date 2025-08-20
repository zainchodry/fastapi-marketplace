
# FastAPI Marketplace API

A full-featured **Online Marketplace API** built using FastAPI. This project helps you understand real-world API design and covers key concepts such as:

- Authentication (JWT)
- User Management
- Product Listings
- Orders
- Reviews
- Payments (Simulated)
- WebSockets (Real-time Chat)
- Database with SQLAlchemy ORM
- Modular Code Structure

---

## ✅ Features
- **User Registration & Login** (JWT authentication)
- **Product Listings** (CRUD operations)
- **Order Management**
- **Customer Reviews**
- **Simulated Payments**
- **Chat System (WebSocket)** for buyer-seller conversations

---

## 🛠 Tech Stack
- **FastAPI** (Backend framework)
- **SQLAlchemy** (ORM)
- **Pydantic** (Data validation)
- **JWT** (Authentication)
- **SQLite** (Local database, can switch to PostgreSQL)

---

## ⚙️ Installation

### 1. Clone the repository:
```bash
git clone https://github.com/zainchodry/fastapi-marketplace.git
cd fastapi-marketplace
```

### 2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate    # Windows
```

### 3. Install dependencies:
```bash
pip install -r requirements.txt
```

### 4. Run migrations (if any):
```bash
# For SQLite, tables auto-create
```

### 5. Start the server:
```bash
uvicorn app.main:app --reload
```

API will be available at: **http://127.0.0.1:8000**

Swagger Docs: **http://127.0.0.1:8000/docs**

---

## 🔑 Authentication
- Register: `POST /auth/register`
- Login: `POST /auth/login` (Returns JWT token)
- Use token in **Authorization** header: `Bearer <token>`

---

## 📌 API Endpoints

### **Auth**
- `POST /auth/register` → Register a new user
- `POST /auth/login` → Login & get JWT token

### **Listings**
- `GET /listings/` → Get all listings
- `POST /listings/` → Create a listing
- `PUT /listings/{id}` → Update a listing
- `DELETE /listings/{id}` → Delete a listing

### **Orders**
- `POST /orders/` → Create an order
- `GET /orders/` → View all orders

### **Reviews**
- `POST /reviews/` → Add review
- `GET /reviews/{product_id}` → Get reviews for a product

### **Payments**
- `POST /payments/` → Simulate a payment

### **Chat**
- WebSocket: `ws://127.0.0.1:8000/ws/{user_id}`

---

## ✅ Testing with Postman
- Import the provided **Postman Collection** (to be created)
- Test APIs with JWT authentication

---

## 🏗 Project Structure
```
fastapi_marketplace/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── auth/
│   │   ├── routes.py
│   │   ├── schemas.py
│   ├── listings/
│   │   ├── routes.py
│   │   ├── schemas.py
│   ├── orders/
│   │   ├── routes.py
│   ├── reviews/
│   │   ├── routes.py
│   ├── chat/
│   │   ├── websocket.py
│
├── requirements.txt
├── README.md
```

---

## 📜 License
MIT License