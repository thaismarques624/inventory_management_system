## 📦 Inventory Management System (Python)

This project is a Python-based inventory management system, originally developed in C++ and later translated to Python while preserving the object-oriented design, modular architecture, and CSV-based data persistence.

The system allows users to add, list, search, update, and remove products, as well as generate simple inventory reports via the command line.

## 🧱 Project Structure
    inventory_management_systemp/
    ├── main.py
    ├── estoque/
    │   ├── estoque.py
    │   └── estoque.csv
    ├── produto/
    │   └── produto.py
    ├── gerenciador/
    │   └── gerenciador.py
    └── README.md

## ⚙️ Features

    ➕ Add product
    📋 List all products
    🔍 Search product by name
    ✏️ Update existing product
    ❌ Remove product
    📊 Display inventory report
    💾 Automatic CSV file persistence

## 🧠 Architecture Overview

The project follows the separation of concerns principle:
- Product
-- Business entity
-- Stores ID, name, and price
- Inventory (Estoque)
-- Manages the product collection
-- Implements CRUD operations
-- Handles CSV file input/output
- Manager (Gerenciador)
-- Handles user interaction
-- Controls menu flow and input validation
- Main
-- Application entry point
-- Initializes objects and controls execution flow

## ▶️ How to Run

Requirements:
- Python 3.9 or higher

Steps
1. Clone the repository or download the files:

    git clone <repository-url>
    cd backup_projeto_crud


2. Run the application:

    python main.py

## 📄 CSV File Format

The estoque.csv file uses the following format:
    id,name,price
    1,Pen,2.50
    2,Pencil,1.50


⚠️ The file is automatically created if it does not exist.

## 🔁 C++ to Python Translation

This project was translated from C++ to Python while preserving:
- Original business logic
- Object-oriented structure
- Equivalent methods (getId → get_id)
- Menu-driven execution flow

Key differences:
- std::cin → input()
- std::cout → print()
- std::vector → Python list

## 🚀 Future Improvements

- SQLite database integration
- Graphical interface (Tkinter or Web)
- More robust data validation
- Unit testing with pytest
- Refactor to a more Pythonic style (@property)

## 👩‍💻 Author

Developed for academic purposes, focusing on:
- Object-Oriented Programming
- Data Structures
- Migration from C++ to Python

## 🌐 Language

⚠️ The system is currently available in Portuguese only.