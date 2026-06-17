\# Inventory Management System



\## Overview



The Inventory Management System is a web-based application developed using Flask and SQLite.



The application allows users to manage product inventory by adding products, updating stock quantities, preventing negative stock values, displaying products, searching products, deleting products, and identifying low-stock items.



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



\---



\## Project Structure



```text

Inventory-Management-System



│── app.py

│── requirements.txt

│── README.md

│── .gitignore



├── templates

│      └── index.html



├── static

│      └── style.css



└── screenshots

&#x20;      ├── home.png

&#x20;      ├── add-product.png

&#x20;      └── error.png

```



\---



\## Setup and Run Instructions



\### Step 1: Clone the repository



```bash

git clone https://github.com/varshareddyr/Inventory-Management-System.git

```



\### Step 2: Navigate to project folder



```bash

cd Inventory-Management-System

```



\### Step 3: Install dependencies



```bash

pip install -r requirements.txt

```



\### Step 4: Run the application



```bash

python app.py

```



\### Step 5: Open the application



Open the browser and visit:



```text

http://127.0.0.1:5000/

```



\---



\## Database



The application uses SQLite database for storing inventory information.



The database stores:



\- Product ID

\- Product Name

\- Stock Quantity



The database is automatically created when the application starts for the first time.



\---



\## Assumptions



\- Stock quantity is maintained as an integer value.

\- Low stock is considered when the quantity is 5 or below.

\- The application is designed for small-scale inventory management.

\- SQLite is used as a lightweight database solution.

\- Users provide valid product information while adding inventory.



\---



\## AI-Assisted Development



During the development of this project, ChatGPT was used as an AI-assisted development tool.



AI assistance was used for understanding Flask application structure, debugging errors, improving UI design, implementing database integration, validating stock management logic, and preparing project documentation. The suggestions and generated code examples were reviewed, tested, and modified according to the project requirements.



The major challenges encountered during development included handling stock validation, preventing negative inventory values, connecting frontend templates with backend routes, integrating SQLite database storage, and improving the overall user experience. AI assistance helped in identifying issues faster and provided guidance for implementing better solutions.



\---



\## Screenshots



\### Home Page



!\[Home Page](screenshots/home.png)



\### Add Product



!\[Add Product](screenshots/add-product.png)



\### Stock Validation



!\[Stock Error](screenshots/error.png)



\---



\## Author



\*\*varshareddyr\*\*



GitHub:



https://github.com/varshareddyr

