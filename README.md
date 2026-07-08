# 💊 Pharmacy Management System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/MySQL-Database-orange?style=for-the-badge&logo=mysql">
  <img src="https://img.shields.io/badge/Tkinter-GUI-green?style=for-the-badge">
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge">
  <img src="https://img.shields.io/badge/License-Educational-red?style=for-the-badge">
</p>

<p align="center">
A modern <strong>Pharmacy Management System</strong> developed using <strong>Python, Tkinter, and MySQL</strong>. The application allows pharmacy owners or medical stores to efficiently manage medicine inventory with a simple and attractive graphical interface.
</p>

---

# 📖 Overview

The **Pharmacy Management System** is a desktop application designed to simplify medicine inventory management. Users can add, search, update, delete, and view medicine records stored in a MySQL database through an intuitive graphical interface.

---

# ✨ Features

- 💊 Add New Medicine
- 🔍 Search Medicine
- ✏️ Update Medicine Details
- 🗑️ Delete Medicine
- 📋 View Complete Inventory
- 🗄️ MySQL Database Integration
- 🎨 Clean and Modern Tkinter GUI
- ⚡ Fast Database Operations
- ✔️ Input Validation
- 📦 Easy Inventory Management

---

# 📂 Project Structure

```
medicin_store_management_py/
│
├── medicin store management/
│   ├── main.py
│   └── database.sql
│
├── README.md
└── .gitignore
```

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3 | Programming Language |
| Tkinter | GUI Development |
| MySQL | Database |
| mysql-connector-python | Database Connectivity |

---

# 📦 Required Libraries

Install the required Python package before running the application.

```bash
pip install mysql-connector-python
```

---

# 🗄️ Database Setup

## Step 1

Open **MySQL Workbench** or any MySQL client.

## Step 2

Create a new database.

```sql
CREATE DATABASE pharmacy_db;
```

## Step 3

Import the provided SQL file.

```
database.sql
```

## Step 4

Open **main.py** and update your MySQL credentials.

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_PASSWORD",
    "database": "pharmacy_db"
}
```

---

# ▶️ How to Run

### Clone the Repository

```bash
git clone https://github.com/GamecraftRahul/medicin_store_management_py.git
```

### Navigate to the Project Folder

```bash
cd medicin_store_management_py
```

### Run the Application

```bash
python "medicin store management/main.py"
```

---

# 🖥️ Application Functions

## ➕ Add Medicine

Store new medicine details in the database.

Information stored includes:

- Medicine Name
- Price
- Quantity
- Category
- Discount

---

## 🔍 Search Medicine

Find any medicine instantly using its name.

---

## ✏️ Update Medicine

Modify existing medicine information such as:

- Price
- Quantity
- Category
- Discount

---

## 🗑️ Delete Medicine

Remove medicines from the inventory.

---

## 📋 View Inventory

Display all medicines in a structured table.

---

# 📊 Database Fields

| Field | Description |
|--------|-------------|
| Item Name | Medicine Name |
| Price | Medicine Price |
| Quantity | Available Stock |
| Category | Medicine Category |
| Discount | Discount Percentage |

---

# 📷 Screenshots

You can add application screenshots here.

```
screenshots/
│
├── Home.png
├── AddMedicine.png
├── SearchMedicine.png
├── Inventory.png
```
---

# 🚀 Future Enhancements

- 👤 User Login System
- 📊 Sales Dashboard
- 🧾 Billing System
- 🛒 Customer Management
- 📦 Supplier Management
- 📅 Expiry Date Tracking
- 📈 Sales Reports
- 📉 Stock Alerts
- 🌙 Dark Mode
- 🖨️ Invoice Printing
- 📤 Export Inventory to Excel/PDF
- 🔐 Admin Authentication

---

# ⚙️ System Requirements

- Windows / Linux / macOS
- Python 3.x
- MySQL Server
- mysql-connector-python

---

# 🐞 Known Issues

- MySQL Server must be running before starting the application.
- Incorrect database credentials will prevent database connection.
- Duplicate medicine names are not allowed.

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository

2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Create a Pull Request

---

# 📄 License

This project is created for **educational and learning purposes**.

You are free to use and modify this project for personal learning.

---

# 👨‍💻 Author

## Rahul Kulkarni

**Python Developer | MySQL Enthusiast | Desktop Application Developer**

---

# ⭐ Show Your Support

If you found this project helpful, please consider giving it a **Star ⭐** on GitHub.

Your support helps motivate future improvements and new open-source projects.

---

<p align="center">
Made with ❤️ using <strong>Python</strong>, <strong>Tkinter</strong> and <strong>MySQL</strong>
</p>
