-- 🗑️ DROP OLD DATABASE (if exists)
DROP DATABASE IF EXISTS pharmacy_db;

-- 🏗️ CREATE DATABASE
CREATE DATABASE pharmacy_db;
USE pharmacy_db;

-- 📦 CREATE TABLE (WITH item_name)
CREATE TABLE medicines (
    item_name VARCHAR(100) PRIMARY KEY,
    price FLOAT NOT NULL,
    quantity INT NOT NULL,
    category VARCHAR(100),
    discount FLOAT DEFAULT 0
);

-- 🧪 INSERT SAMPLE DATA
INSERT INTO medicines (item_name, price, quantity, category, discount) VALUES
('Paracetamol', 25.00, 100, 'Tablet', 5),
('Cough Syrup', 80.50, 50, 'Liquid', 10),
('Vicks Vaporub', 45.00, 30, 'Ointment', 0),
('Dolo 650', 20.00, 120, 'Tablet', 2),
('Cetirizine', 15.00, 200, 'Tablet', 0);

-- 🔍 CHECK DATA
SELECT * FROM medicines;