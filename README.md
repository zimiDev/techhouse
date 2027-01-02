# Tech House CLI

> Python terminal application. For the separate browser storefront, see [Tech House Web](https://github.com/zimiDev/tech.house).

## Run locally

```sh
python main.py
```

🏪 Tech House – Household Appliance Store (Python)

Tech House is a console-based Python application that simulates the operation of a household appliance store.
The system allows customers to browse products, manage a shopping cart, place orders, and benefit from membership-based discounts, while administrators can manage inventory, customers, and sales statistics.

🚀 Features
🛒 Customer Side

View products by category

Search products by name

Add, update, and remove items from cart

Place orders with home delivery or store pickup

Customer registration system

Membership levels (Bronze, Silver, Gold, Business)

Automatic discount and loyalty points calculation

View purchase history

Membership information and support section

🛠 Admin Panel

Secure admin login

Add, edit, and delete products

Manage warehouse stock

View all customers

Sales reports and statistics

Low-stock and out-of-stock alerts

Inventory value overview

🧱 Technologies Used

Python 3

Object-Oriented Programming (OOP)

Command Line Interface (CLI)

📁 Project Structure
tech-house/
│── main.py        # Main application and menus
│── database.py    # Data models and business logic
│── admin.py       # Admin panel functions

▶️ How to Run

Make sure Python 3 is installed, then run:

python main.py

🎯 Purpose

This project is built for educational purposes to practice Python fundamentals, object-oriented programming, and real-world store management logic in a console environment.

## Regression tests

```sh
python -m unittest -v
```

Cart quantities must be positive integers and within current stock. Checkout validates all items before changing inventory, avoiding partial orders when an item becomes unavailable. This remains an in-memory educational simulator; its demo credentials and sample data are not suitable for production.

## Inventory and sales report

Admin menu option 9 adds a tested aggregate report: gross sales before discounts, units sold, inventory value and low-stock alerts. Reports are derived from the in-memory models without exporting customer details.

Architecture: CLI menus → business models → aggregate report. Demo credentials and in-memory data are intentionally not a production authentication or persistence solution.
