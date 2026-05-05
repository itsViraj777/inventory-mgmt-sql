# SQL Inventory Management Application

## Overview

This project is a simple inventory management web application built using Flask and SQLite. It demonstrates basic full-stack development concepts, including database integration, backend routing, and dynamic web page rendering.

The application allows users to view product inventory and identify items that need restocking based on predefined reorder levels.

---

## Features

* Display all inventory items
* Track product quantity and reorder levels
* Identify low-stock items automatically
* Lightweight setup using SQLite (no external database required)
* Simple and clean user interface

---

## Tech Stack

* Backend: Python (Flask)
* Database: SQLite
* Frontend: HTML, CSS
* Templating: Jinja2

---

## Project Structure

sql-inventory-app/

├── app.py
├── inventory.db
├── requirements.txt
├── README.md

├── templates/
│   ├── index.html
│   └── low_stock.html

└── static/
└── style.css

---

## Setup Instructions

### 1. Clone the Repository

git clone https://github.com/yourusername/sql-inventory-app.git
cd sql-inventory-app

### 2. Install Dependencies

pip install -r requirements.txt

### 3. Run the Application

python app.py

### 4. Access the Application

Open your browser and go to:
http://127.0.0.1:5000

---

## Database Details

* The application uses SQLite, which requires no external installation.
* The database file (`inventory.db`) is created automatically on first run.
* A `products` table is initialized with the following fields:

  * id (Primary Key)
  * name (Text)
  * quantity (Integer)
  * reorder_level (Integer)

---

## Core Functionality

* Fetch all products from the database and display them on the homepage.
* Identify low-stock items using the condition:
  quantity <= reorder_level
* Render dynamic content using Flask templates.

---

## Future Improvements

* Add product creation form
* Implement update and delete functionality
* Add search and filtering features
* Improve UI styling

---

## License

This project is intended for educational purposes.
