\# Inventory Management System



\## Overview



The Inventory Management System is a web-based application developed using Flask and SQLite.



The application helps manage product inventory by allowing users to add products, update stock quantities, prevent negative stock values, search products, delete products, and identify low-stock items.



This project was developed as part of a technical case study evaluation.



\---



\## Features



\- Add new products to inventory

\- Display all available products

\- Increase stock quantity

\- Remove stock quantity

\- Prevent stock from becoming negative

\- Show low-stock products

\- Search products by name

\- Delete products

\- Store inventory data using SQLite database

\- User-friendly web interface



\---



\## Technology Stack



\### Backend

\- Python

\- Flask Framework



\### Database

\- SQLite



\### Frontend

\- HTML

\- CSS

\- Jinja2 Templates



\### Development Tools

\- Visual Studio Code

\- Git and GitHub

\- ChatGPT (AI-assisted development)



\## Project Structure





Inventory-Management-System



│── app.py

│── requirements.txt

│── README.md

│── .gitignore



├── templates

│      └── index.html



└── static

&#x20;      └── style.css



\---



\## Setup and Run Instructions



\### Step 1: Clone the repository

git clone https://github.com/varshareddyr/Inventory-Management-System.git





\### Step 2: Navigate to project folder





cd Inventory-Management-System





\### Step 3: Install dependencies





pip install -r requirements.txt





\### Step 4: Run the application





python app.py





\### Step 5: Open in browser





http://127.0.0.1:5000/





\---



\## Database



The application uses SQLite database for storing inventory information.



The database stores:



\- Product ID

\- Product Name

\- Stock Quantity



The database is automatically created when the application starts.



\---



\## Assumptions



\- Stock quantity is maintained as an integer value.

\- Low stock is considered when quantity is 5 or below.

\- The application is designed for small-scale inventory management.

\- SQLite is used as a lightweight database solution.

\- Users enter valid product information.



\---



\## AI-Assisted Development



ChatGPT was used as an AI-assisted development tool during the development of this project.



AI assistance was used for Flask application structure, debugging errors, improving UI design, database integration guidance, and preparing project documentation.



The suggestions and generated code were reviewed, tested, and modified according to the project requirements.



Challenges faced during development included handling stock validation, connecting frontend templates with backend logic, migrating from temporary storage to SQLite database, and improving the overall user experience.



\---



\## Screenshots



Screenshots of the application can be added here:



1\. Main inventory page

2\. Add product functionality

3\. Stock update functionality

4\. Negative stock validation message



\---



\## Author



\*\*varshareddyr\*\*



GitHub:

https://github.com/varshareddyr

