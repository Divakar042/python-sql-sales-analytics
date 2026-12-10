USE sales_db;

INSERT INTO customers (customer_id, customer_name, city) VALUES
(1, 'Ravi Kumar', 'Hyderabad'),
(2, 'Arun Kumar', 'Chennai'),
(3, 'Priya Sharma', 'Bengaluru'),
(4, 'Neha Reddy', 'Hyderabad'),
(5, 'Kiran Rao', 'Vijayawada'),
(6, 'Meena Das', 'Chennai'),
(7, 'Rahul Verma', 'Pune'),
(8, 'Ananya Iyer', 'Bengaluru')
ON DUPLICATE KEY UPDATE customer_name = VALUES(customer_name), city = VALUES(city);

INSERT INTO products (product_id, product_name, category, list_price) VALUES
(1, 'Laptop', 'Electronics', 55000.00),
(2, 'Smartphone', 'Electronics', 20000.00),
(3, 'Headphones', 'Accessories', 2000.00),
(4, 'Keyboard', 'Accessories', 1500.00),
(5, 'Monitor', 'Electronics', 12000.00)
ON DUPLICATE KEY UPDATE product_name = VALUES(product_name), category = VALUES(category), list_price = VALUES(list_price);

INSERT INTO sales (sale_id, customer_id, product_id, sale_date, quantity, unit_price) VALUES
(1,1,1,'2025-01-05',1,55000),(2,2,2,'2025-01-12',2,20000),(3,3,3,'2025-01-19',3,2000),
(4,4,1,'2025-02-03',1,54000),(5,5,4,'2025-02-14',4,1500),(6,6,2,'2025-02-21',2,19500),
(7,7,5,'2025-03-04',2,12000),(8,8,1,'2025-03-15',1,55000),(9,1,3,'2025-03-25',5,1900),
(10,2,2,'2025-04-02',3,20000),(11,3,5,'2025-04-13',1,11800),(12,4,4,'2025-04-24',5,1450),
(13,5,1,'2025-05-06',2,55000),(14,6,2,'2025-05-17',3,19800),(15,7,3,'2025-05-26',4,2000),
(16,8,5,'2025-06-07',2,12000),(17,1,1,'2025-06-16',1,56000),(18,2,4,'2025-06-27',6,1500),
(19,3,2,'2025-07-05',4,20000),(20,4,5,'2025-07-14',2,12100),(21,5,3,'2025-07-23',6,1950),
(22,6,1,'2025-08-02',1,55000),(23,7,2,'2025-08-12',4,20500),(24,8,4,'2025-08-25',5,1500),
(25,1,5,'2025-09-03',3,12000),(26,2,1,'2025-09-15',1,55500),(27,3,3,'2025-09-24',8,2000),
(28,4,2,'2025-10-04',5,20000),(29,5,4,'2025-10-16',7,1450),(30,6,5,'2025-10-28',2,11900),
(31,7,1,'2025-11-06',2,55000),(32,8,2,'2025-11-17',4,20000),(33,1,3,'2025-11-26',7,1950),
(34,2,5,'2025-12-05',3,12000),(35,3,1,'2025-12-14',1,56000),(36,4,2,'2025-12-23',5,19800)
ON DUPLICATE KEY UPDATE customer_id = VALUES(customer_id);
