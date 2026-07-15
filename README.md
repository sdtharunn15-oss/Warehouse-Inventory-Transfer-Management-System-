Warehouse Inventory Transfer Management System

Overview

The **Warehouse Inventory Transfer Management System** is a FastAPI-based backend application designed to manage warehouses, products, and stock transfers between warehouses. The application provides secure JWT authentication, role-based authorization, inventory management, transfer tracking, reporting, and search functionality.



Features

* JWT Authentication
* Role-Based Authorization
* Warehouse Management
* Product Management
* Stock Transfer Management
* Warehouse Inventory Report
* Product Search
* Transfer Status Filter
* Pagination
* Input Validation
* SQLite Database
* Interactive Swagger API Documentation
* Automated Unit Testing using Pytest



Technology Stack

* Python 3.9+
* FastAPI
* SQLAlchemy
* Pydantic
* SQLite
* JWT Authentication
* Passlib (bcrypt)
* Uvicorn
* Pytest



Project Structure


warehouse_inventory_transfer_management_system/
│
├── app/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── utils/
│   ├── auth.py
│   ├── database.py
│   ├── dependencies.py
│   └── main.py
│
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_warehouses.py
│   ├── test_products.py
│   ├── test_transfers.py
│   └── test_reports.py
│
├── requirements.txt
├── README.md
└── warehouse_inventory.db




User Roles

Admin

* Register/Login
* Manage Warehouses
* Manage Products
* Manage Transfers
* View Reports

Warehouse Manager

* Register/Login
* Manage Products
* Manage Transfers
* View Reports



Authentication APIs

Register


POST /auth/register


Login


POST /auth/login




Warehouse APIs

| Method | Endpoint         |
| ------ | ---------------- |
| POST   | /warehouses      |
| GET    | /warehouses      |
| GET    | /warehouses/{id} |
| PUT    | /warehouses/{id} |
| DELETE | /warehouses/{id} |



Product APIs

| Method | Endpoint       |
| ------ | -------------- |
| POST   | /products      |
| GET    | /products      |
| PUT    | /products/{id} |



Transfer APIs

| Method | Endpoint        |
| ------ | --------------- |
| POST   | /transfers      |
| GET    | /transfers      |
| GET    | /transfers/{id} |
| PUT    | /transfers/{id} |



Reports APIs

Warehouse Inventory


GET /reports/inventory


Search Products


GET /reports/products?sku=


GET /reports/products?name=


Transfer Status


GET /reports/transfers?status=

Pagination


GET /reports/products/page?page=1&limit=10




Business Rules

* JWT Authentication is required.
* SKU must be unique.
* Stock quantity must be greater than zero.
* Source and destination warehouses cannot be the same.
* Stock cannot be transferred if the available quantity is insufficient.
* Completed transfers update inventory.
* Cancelled transfers do not affect inventory.
* Admin can access all modules.
* Warehouse Managers can manage products and transfers.



Installation

Clone Repository

bash
git clone <repository-url>


Navigate to Project

bash
cd warehouse_inventory_transfer_management_system


Create Virtual Environment

bash
python -m venv venv


Activate Virtual Environment

Windows

bash
venv\Scripts\activate


Install Dependencies

bash
pip install -r requirements.txt



Run the Application

bash
uvicorn app.main:app --reload


Application URL


http://127.0.0.1:8000


Swagger Documentation


http://127.0.0.1:8000/docs




Running Tests

bash
pytest




 Validation

* Unique SKU validation
* Quantity greater than zero
* Role-based authorization
* JWT token validation
* Warehouse existence validation
* Product existence validation
* Transfer validation



Future Enhancements

* PostgreSQL Support
* Docker Deployment
* Inventory Audit Logs
* Email Notifications
* Barcode & QR Code Support
* Dashboard Analytics
* Export Reports (Excel/PDF)



Author

Tharun


