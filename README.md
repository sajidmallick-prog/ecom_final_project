🛒 Django E-Commerce Website – PShop

A full-stack E-Commerce Web Application built using Django that supports user authentication, product management, cart and checkout flow, secure online payments, and admin control.
This project demonstrates real-world e-commerce functionality with clean backend logic and scalable design.

🚀 Features
👤 User Features

User Registration & Login (JWT-based where applicable)

Email verification / OTP-based activation

Product browsing & search

Add to Cart / Update Cart / Remove Items

Address management before checkout

Secure Checkout & Order Placement

Razorpay Payment Gateway Integration

Order history & invoice generation (PDF)

🛠 Admin Features

Product, Category & Stock Management

User & Order Management

Payment & Order Status Tracking

Dashboard for monitoring sales

🧰 Tech Stack

Backend

Python

Django

Django REST Framework (DRF)

JWT Authentication

Frontend

HTML

CSS

Bootstrap

JavaScript

AJAX / jQuery

Database

PostgreSQL / SQLite (development)

Tools

Git & GitHub

Razorpay API

ReportLab (PDF Invoice)

📂 Project Structure
ecom_final_project/
│
├── accounts/          # Authentication & user management
├── products/          # Product & category management
├── cart/              # Cart logic
├── orders/            # Order & checkout flow
├── payments/          # Razorpay integration
├── templates/         # HTML templates
├── static/            # CSS, JS, Images
├── media/             # Uploaded product images
├── manage.py
└── requirements.txt

⚙️ Installation & Setup

1️⃣ Clone the Repository
git clone https://github.com/sajidmallick-prog/ecommerce_project.git
cd ecommerce_project

2️⃣ Create Virtual Environment
python -m venv env
source env/bin/activate   # Mac/Linux
env\Scripts\activate      # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Configure Environment Variables

Create a .env file and add:

SECRET_KEY=your_secret_key
DEBUG=True
RAZORPAY_KEY_ID=your_key_id
RAZORPAY_KEY_SECRET=your_key_secret

5️⃣ Run Migrations
python manage.py makemigrations
python manage.py migrate

6️⃣ Create Superuser
python manage.py createsuperuser

7️⃣ Run Server
python manage.py runserver


Open in browser:
👉 http://127.0.0.1:8000/
