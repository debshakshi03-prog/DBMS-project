USE smartfarm_management;

-- 1. Drop dependent / child tables first
DROP TABLE IF EXISTS Farm_Pest_Records;
DROP TABLE IF EXISTS Fertilizer_Usage;
DROP TABLE IF EXISTS Sales;
DROP TABLE IF EXISTS Equipment_Allocation;
DROP TABLE IF EXISTS Irrigation;
DROP TABLE IF EXISTS Weather_Data;
DROP TABLE IF EXISTS Market_Price;

-- 2. Drop tables that depend on others
DROP TABLE IF EXISTS Farm_Crops;
DROP TABLE IF EXISTS Insurance;
DROP TABLE IF EXISTS Loans;
DROP TABLE IF EXISTS Soil_Data;
DROP TABLE IF EXISTS Farmer_Phones;

-- 3. Drop independent / parent tables last
DROP TABLE IF EXISTS Farms;
DROP TABLE IF EXISTS Crops;
DROP TABLE IF EXISTS Equipment;
DROP TABLE IF EXISTS Fertilizer;
DROP TABLE IF EXISTS Government_Schemes;
DROP TABLE IF EXISTS Farmers;
drop table if exists pest_diseases;
CREATE TABLE Farmers (
    farmer_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    gender VARCHAR(10),
    address VARCHAR(200),
    date_of_birth DATE
);

CREATE TABLE Farmer_Phones (
    phone_id INT PRIMARY KEY AUTO_INCREMENT,
    farmer_id INT,
    phone_number VARCHAR(20),
    FOREIGN KEY (farmer_id) REFERENCES Farmers(farmer_id)
);

CREATE TABLE Government_Schemes (
    scheme_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    description TEXT,
    benefit_amount DECIMAL(10,2)
);

CREATE TABLE Fertilizer (
    fertilizer_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    type VARCHAR(50),
    manufacturer VARCHAR(100),
    price DECIMAL(10,2)
);

CREATE TABLE Farms (
    farm_id INT PRIMARY KEY AUTO_INCREMENT,
    farmer_id INT,
    location VARCHAR(100),
    size DECIMAL(10,2),
    soil_type VARCHAR(50),
    FOREIGN KEY (farmer_id) REFERENCES Farmers(farmer_id)
);

CREATE TABLE Equipment (
    equipment_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    type VARCHAR(50),
    purchase_date DATE,
    cost DECIMAL(10,2)
);

CREATE TABLE Crops (
    crop_id INT PRIMARY KEY AUTO_INCREMENT,
    crop_name VARCHAR(100),
    crop_type VARCHAR(50),
    growing_season VARCHAR(50),
    avg_yield DECIMAL(10,2)
);

CREATE TABLE Loans (
    loan_id INT PRIMARY KEY AUTO_INCREMENT,
    farmer_id INT,
    amount DECIMAL(10,2),
    bank_name VARCHAR(100),
    issue_date DATE,
    due_date DATE,
    status VARCHAR(20),
    FOREIGN KEY (farmer_id) REFERENCES Farmers(farmer_id)
);
;

CREATE TABLE Pest_Diseases (
    pest_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    type VARCHAR(50),
    symptoms TEXT,
    remedy TEXT
);

CREATE TABLE Farm_Crops (
    farm_crop_id INT PRIMARY KEY AUTO_INCREMENT,
    farm_id INT,
    crop_id INT,
    season VARCHAR(20),
    year INT,
    FOREIGN KEY (farm_id) REFERENCES Farms(farm_id),
    FOREIGN KEY (crop_id) REFERENCES Crops(crop_id)
);

CREATE TABLE Farm_Pest_Records (
    record_id INT PRIMARY KEY AUTO_INCREMENT,
    farm_crop_id INT,
    pest_id INT,
    detection_date DATE,
    treatment TEXT,
    FOREIGN KEY (farm_crop_id) REFERENCES Farm_Crops(farm_crop_id),
    FOREIGN KEY (pest_id) REFERENCES Pest_Diseases(pest_id)
);

CREATE TABLE Soil_Data (
    soil_id INT PRIMARY KEY AUTO_INCREMENT,
    farm_id INT,
    test_date DATE,
    ph_level DECIMAL(4,2),
    nitrogen DECIMAL(10,2),
    potassium DECIMAL(10,2),
    phosphorus DECIMAL(10,2),
    FOREIGN KEY (farm_id) REFERENCES Farms(farm_id)
);

CREATE TABLE Equipment_Allocation (
    allocation_id INT PRIMARY KEY AUTO_INCREMENT,
    equipment_id INT,
    farm_id INT,
    start_date DATE,
    end_date DATE,
    FOREIGN KEY (equipment_id) REFERENCES Equipment(equipment_id),
    FOREIGN KEY (farm_id) REFERENCES Farms(farm_id)
);

CREATE TABLE Irrigation (
    irrigation_id INT PRIMARY KEY AUTO_INCREMENT,
    farm_id INT,
    method VARCHAR(50),
    water_source VARCHAR(50),
    irrigation_date DATE,
    water_used DECIMAL(10,2),
    FOREIGN KEY (farm_id) REFERENCES Farms(farm_id)
);

CREATE TABLE Weather_Data (
    weather_id INT PRIMARY KEY AUTO_INCREMENT,
    farm_id INT,
    date DATE,
    temperature DECIMAL(5,2),
    rainfall DECIMAL(5,2),
    humidity DECIMAL(5,2),
    FOREIGN KEY (farm_id) REFERENCES Farms(farm_id)
);

CREATE TABLE Market_Price (
    market_id INT PRIMARY KEY AUTO_INCREMENT,
    crop_id INT,
    date DATE,
    price_per_unit DECIMAL(10,2),
    market_location VARCHAR(100),
    FOREIGN KEY (crop_id) REFERENCES Crops(crop_id)
);


CREATE TABLE Insurance (
    insurance_id INT PRIMARY KEY AUTO_INCREMENT,
    farmer_id INT,
    crop_id INT,
    policy_number VARCHAR(50),
    start_date DATE,
    end_date DATE,
    coverage_amount DECIMAL(10,2),
    FOREIGN KEY (farmer_id) REFERENCES Farmers(farmer_id),
    FOREIGN KEY (crop_id) REFERENCES Crops(crop_id)
);

CREATE TABLE Fertilizer_Usage (
    usage_id INT PRIMARY KEY AUTO_INCREMENT,
    farm_crop_id INT,
    fertilizer_id INT,
    quantity DECIMAL(10,2),
    date_applied DATE,
    FOREIGN KEY (farm_crop_id) REFERENCES Farm_Crops(farm_crop_id),
    FOREIGN KEY (fertilizer_id) REFERENCES Fertilizer(fertilizer_id)
);

CREATE TABLE Sales (
    sales_id INT PRIMARY KEY AUTO_INCREMENT,
    farm_crop_id INT,
    quantity DECIMAL(10,2),
    price_per_unit DECIMAL(10,2),
    buyer_name VARCHAR(100),
    sale_date DATE,
    FOREIGN KEY (farm_crop_id) REFERENCES Farm_Crops(farm_crop_id)
);
-- ===============================
-- 1️⃣ Farmers
-- ===============================
INSERT INTO Farmers (name, gender, address, date_of_birth) VALUES
('Raju Ahmed', 'Male', 'Dhaka', '1985-03-12'),
('Fatema Begum', 'Female', 'Chittagong', '1990-07-21'),
('Sohan Ali', 'Male', 'Rajshahi', '1978-11-05'),
('Anika Rahman', 'Female', 'Sylhet', '1988-02-18'),
('Jahid Hasan', 'Male', 'Khulna', '1992-09-09'),
('Mina Khatun', 'Female', 'Barisal', '1987-12-25'),
('Shakib Hossain', 'Male', 'Comilla', '1983-04-10'),
('Rina Akter', 'Female', 'Dinajpur', '1991-11-11'),
('Tariq Iqbal', 'Male', 'Noakhali', '1989-08-08'),
('Farzana Parvin', 'Female', 'Mymensingh', '1993-06-06');

-- ===============================
-- 2️⃣ Farmer_Phones
-- ===============================
INSERT INTO Farmer_Phones (farmer_id, phone_number) VALUES
(11,'01711111111'),
(12,'01722222222'),
(13,'01733333333'),
(14,'01744444444'),
(15,'01755555555'),
(16,'01766666666'),
(17,'01777777777'),
(18,'01788888888'),
(19,'01799999999'),
(20,'01800000000');

-- ===============================
-- 3️⃣ Government_Schemes
-- ===============================
INSERT INTO Government_Schemes (name, description, benefit_amount) VALUES
('Subsidy on Fertilizer', 'Government provides discount on fertilizers', 5000.00),
('Crop Insurance', 'Financial support in case of crop loss', 10000.00),
('Irrigation Subsidy', 'Support for irrigation system', 7000.00),
('Organic Farming Support', 'Assistance for organic farming', 6000.00),
('Seed Distribution', 'Free seeds for farmers', 3000.00),
('Farm Mechanization', 'Support for machinery', 12000.00),
('Soil Testing Program', 'Free soil test for farms', 1500.00),
('Youth Farmer Program', 'Support for young farmers', 4000.00),
('Women Farmer Program', 'Financial support for women farmers', 4500.00),
('Climate Resilient Farming', 'Support to adapt climate resilient methods', 8000.00);

-- ===============================
-- 4️⃣ Fertilizer
-- ===============================
INSERT INTO Fertilizer (name, type, manufacturer, price) VALUES
('Urea','Nitrogen','Bangla Fert','50.00'),
('DAP','Phosphorus','AgroChem','80.00'),
('Potash','Potassium','Bangla Fert','70.00'),
('NPK 15-15-15','Mixed','AgroChem','90.00'),
('Ammonium Sulphate','Nitrogen','Bangla Fert','60.00'),
('Organic Compost','Organic','Local Producer','40.00'),
('Zinc Sulphate','Micronutrient','AgroChem','55.00'),
('Gypsum','Soil Amendment','Bangla Fert','45.00'),
('Borax','Micronutrient','AgroChem','65.00'),
('Muriate of Potash','Potassium','Bangla Fert','75.00');

-- ===============================
-- 5️⃣ Farms
-- ===============================
INSERT INTO Farms (farmer_id, location, size, soil_type) VALUES
(11,'Dhaka North',1.5,'Loamy'),
(12,'Chittagong South',2.0,'Sandy'),
(13,'Rajshahi East',3.0,'Clay'),
(14,'Sylhet West',1.2,'Loamy'),
(15,'Khulna North',2.5,'Silty'),
(16,'Barisal South',1.8,'Clay'),
(17,'Comilla East',2.2,'Sandy'),
(18,'Dinajpur West',3.5,'Loamy'),
(19,'Noakhali East',2.8,'Silty'),
(20,'Mymensingh North',1.6,'Clay');

-- ===============================
-- 6️⃣ Equipment
-- ===============================
INSERT INTO Equipment (name, type, purchase_date, cost) VALUES
('Tractor','Vehicle','2022-03-10',500000.00),
('Plough','Tool','2021-06-15',25000.00),
('Sprayer','Tool','2022-01-20',15000.00),
('Irrigation Pump','Machine','2021-12-05',35000.00),
('Seeder','Machine','2022-02-28',40000.00),
('Harvester','Machine','2020-11-12',120000.00),
('Cultivator','Tool','2021-09-18',30000.00),
('Weeder','Tool','2022-04-25',5000.00),
('Fertilizer Spreader','Machine','2021-08-08',20000.00),
('Sprinkler','Machine','2022-05-10',10000.00);

-- ===============================
-- 7️⃣ Crops
-- ===============================
INSERT INTO Crops (crop_name, crop_type, growing_season, avg_yield) VALUES
('Rice', 'Grain', 'Kharif', 4.5),
('Wheat', 'Grain', 'Rabi', 3.8),
('Maize', 'Grain', 'Kharif', 5.2),
('Potato', 'Vegetable', 'Winter', 2.7),
('Tomato', 'Vegetable', 'Summer', 1.9),
('Sugarcane', 'Cash Crop', 'Annual', 6.5),
('Jute', 'Fiber', 'Monsoon', 3.2),
('Soybean', 'Legume', 'Kharif', 2.5),
('Onion', 'Vegetable', 'Winter', 1.4),
('Mustard', 'Oilseed', 'Rabi', 1.8);

-- ===============================
-- 8️⃣ Loans
-- ===============================
INSERT INTO Loans (farmer_id, amount, bank_name, issue_date, due_date, status) VALUES
(11,50000,'Sonali Bank','2023-01-10','2024-01-10','Ongoing'),
(12,30000,'Agrani Bank','2022-05-15','2023-05-15','Paid'),
(13,45000,'BRAC Bank','2023-03-20','2024-03-20','Ongoing'),
(14,60000,'Janata Bank','2023-02-05','2024-02-05','Ongoing'),
(15,35000,'Islami Bank','2022-08-10','2023-08-10','Paid'),
(16,40000,'Dutch Bangla','2023-04-15','2024-04-15','Ongoing'),
(17,55000,'Sonali Bank','2022-11-01','2023-11-01','Paid'),
(18,70000,'BRAC Bank','2023-05-20','2024-05-20','Ongoing'),
(19,25000,'Agrani Bank','2022-06-25','2023-06-25','Paid'),
(20,30000,'Janata Bank','2023-07-10','2024-07-10','Ongoing');

-- ===============================
-- 9️⃣ Pest_Diseases
-- ===============================
INSERT INTO Pest_Diseases (name, type, symptoms, remedy) VALUES
('Rice Blast','Fungal','Leaf spots','Fungicide spray'),
('Stem Borer','Insect','Stem damage','Insecticide use'),
('Leaf Spot','Fungal','Brown spots','Remove infected leaves'),
('Aphids','Insect','Yellow leaves','Neem oil spray'),
('Blight','Bacterial','Leaf wilting','Copper-based spray'),
('Fruit Fly','Insect','Fruit damage','Traps & insecticide'),
('Rust','Fungal','Orange pustules','Fungicide'),
('Root Rot','Fungal','Root decay','Improve drainage'),
('Whitefly','Insect','Yellowing','Insecticide'),
('Nematode','Parasitic','Root galls','Crop rotation');

-- ===============================
-- 10️⃣ Farm_Crops
-- ===============================
INSERT INTO Farm_Crops (farm_id, crop_id, season, year) VALUES
(21,21,'Monsoon',2023),
(22,22,'Winter',2023),
(23,23,'Summer',2023),
(24,24,'Winter',2023),
(25,25,'Summer',2023),
(26,26,'Winter',2023),
(27,27,'Year-round',2023),
(28,28,'Summer',2023),
(29,29,'Winter',2023),
(30,30,'Year-round',2023);

-- ===============================
-- 11️⃣ Farm_Pest_Records
-- ===============================
INSERT INTO Farm_Pest_Records (farm_crop_id, pest_id, detection_date, treatment) VALUES
(21,21,'2023-07-10','Fungicide spray'),
(22,22,'2023-08-12','Insecticide use'),
(23,23,'2023-06-15','Remove infected leaves'),
(24,24,'2023-05-20','Neem oil spray'),
(25,25,'2023-09-10','Copper-based spray'),
(26,26,'2023-07-22','Traps & insecticide'),
(27,27,'2023-08-05','Fungicide'),
(28,28,'2023-06-18','Improve drainage'),
(29,29,'2023-07-25','Insecticide'),
(30,30,'2023-09-01','Crop rotation');

-- ===============================
-- 12️⃣ Soil_Data
-- ===============================
INSERT INTO Soil_Data (farm_id, test_date, ph_level, nitrogen, potassium, phosphorus) VALUES
(21,'2023-01-10',6.5,0.8,0.5,0.3),
(22,'2023-02-12',6.8,0.9,0.6,0.4),
(23,'2023-03-15',6.2,0.7,0.4,0.3),
(24,'2023-04-18',6.7,0.85,0.55,0.35),
(25,'2023-05-20',6.4,0.8,0.5,0.3),
(26,'2023-06-25',6.6,0.9,0.6,0.4),
(27,'2023-07-10',6.5,0.75,0.45,0.3),
(28,'2023-08-15',6.7,0.8,0.5,0.35),
(29,'2023-09-20',6.3,0.7,0.4,0.3),
(30,'2023-10-25',6.6,0.85,0.55,0.35);

-- ===============================
-- 13️⃣ Equipment_Allocation
-- ===============================
INSERT INTO Equipment_Allocation (equipment_id, farm_id, start_date, end_date) VALUES
(21,21,'2023-01-10','2023-01-20'),
(22,22,'2023-02-05','2023-02-15'),
(23,23,'2023-03-01','2023-03-10'),
(24,24,'2023-04-10','2023-04-20'),
(25,25,'2023-05-05','2023-05-15'),
(26,26,'2023-06-01','2023-06-10'),
(27,27,'2023-07-10','2023-07-20'),
(28,28,'2023-08-05','2023-08-15'),
(29,29,'2023-09-01','2023-09-10'),
(30,30,'2023-10-05','2023-10-15');

-- ===============================
-- 14️⃣ Irrigation
-- ===============================
INSERT INTO Irrigation (farm_id, method, water_source, irrigation_date, water_used) VALUES
(21,'Drip','Well','2023-03-10',500.0),
(22,'Sprinkler','Canal','2023-03-12',600.0),
(23,'Flood','River','2023-03-15',800.0),
(24,'Drip','Well','2023-03-18',400.0),
(25,'Sprinkler','Canal','2023-03-20',550.0),
(26,'Flood','River','2023-03-22',750.0),
(27,'Drip','Well','2023-03-25',500.0),
(28,'Sprinkler','Canal','2023-03-28',600.0),
(29,'Flood','River','2023-03-30',800.0),
(30,'Drip','Well','2023-04-02',450.0);

-- ===============================
-- 15️⃣ Weather_Data
-- ===============================
INSERT INTO Weather_Data (farm_id, date, temperature, rainfall, humidity) VALUES
(21,'2023-01-10',30.5,12.0,70.0),
(22,'2023-01-11',28.0,8.0,65.0),
(23,'2023-01-12',29.5,10.0,68.0),
(24,'2023-01-13',31.0,15.0,72.0),
(25,'2023-01-14',27.5,5.0,60.0),
(26,'2023-01-15',30.0,12.0,70.0),
(27,'2023-01-16',29.0,10.0,68.0),
(28,'2023-01-17',28.5,8.0,65.0),
(29,'2023-01-18',30.5,12.0,70.0),
(30,'2023-01-19',31.0,15.0,72.0);

-- ===============================
-- 16️⃣ Market_Price
-- ===============================
INSERT INTO Market_Price (crop_id, date, price_per_unit, market_location) VALUES
(21,'2023-01-10',40.0,'Dhaka'),
(22,'2023-01-11',35.0,'Chittagong'),
(23,'2023-01-12',30.0,'Rajshahi'),
(24,'2023-01-13',25.0,'Sylhet'),
(25,'2023-01-14',50.0,'Khulna'),
(26,'2023-01-15',45.0,'Barisal'),
(27,'2023-01-16',60.0,'Comilla'),
(28,'2023-01-17',55.0,'Dinajpur'),
(29,'2023-01-18',35.0,'Noakhali'),
(30,'2023-01-19',50.0,'Mymensingh');

-- ===============================
-- 17️⃣ Insurance
-- ===============================
INSERT INTO Insurance (farmer_id, crop_id, policy_number, start_date, end_date, coverage_amount) VALUES
(11,21,'POL001','2023-01-01','2023-12-31',100000.0),
(12,22,'POL002','2023-01-05','2023-12-31',50000.0),
(13,23,'POL003','2023-01-10','2023-12-31',75000.0),
(14,24,'POL004','2023-01-15','2023-12-31',60000.0),
(15,25,'POL005','2023-01-20','2023-12-31',45000.0),
(16,26,'POL006','2023-01-25','2023-12-31',50000.0),
(17,27,'POL007','2023-02-01','2023-12-31',90000.0),
(18,28,'POL008','2023-02-05','2023-12-31',40000.0),
(19,29,'POL009','2023-02-10','2023-12-31',55000.0),
(20,30,'POL010','2023-02-15','2023-12-31',60000.0);

-- ===============================
-- 18️⃣ Fertilizer_Usage
-- ===============================
INSERT INTO Fertilizer_Usage (farm_crop_id, fertilizer_id, quantity, date_applied) VALUES
(21,21,50,'2023-01-10'),
(22,22,40,'2023-01-12'),
(23,23,60,'2023-01-15'),
(24,24,55,'2023-01-18'),
(25,25,45,'2023-01-20'),
(26,26,50,'2023-01-22'),
(27,27,60,'2023-01-25'),
(28,28,55,'2023-01-28'),
(29,29,45,'2023-01-30'),
(30,30,50,'2023-02-02');

-- ===============================
-- 19️⃣ Sales
-- ===============================
INSERT INTO Sales (farm_crop_id, quantity, price_per_unit, buyer_name, sale_date) VALUES
(21,100,40,'Buyer A','2023-02-10'),
(22,120,35,'Buyer B','2023-02-12'),
(23,150,30,'Buyer C','2023-02-15'),
(24,130,25,'Buyer D','2023-02-18'),
(25,110,50,'Buyer E','2023-02-20'),
(26,140,45,'Buyer F','2023-02-22'),
(27,160,60,'Buyer G','2023-02-25'),
(28,120,55,'Buyer H','2023-02-28'),
(29,100,35,'Buyer I','2022-03-28'),
(30,170,35,'Buyer J','2022-07-25');

select * from sales;


DELETE FROM Sales;
DELETE FROM Fertilizer_Usage;
DELETE FROM Insurance;
DELETE FROM Market_Price;
DELETE FROM Weather_Data;
DELETE FROM Irrigation;
DELETE FROM Equipment_Allocation;
DELETE FROM Soil_Data;
DELETE FROM Farm_Pest_Records;
DELETE FROM Farm_Crops;
DELETE FROM Pest_Diseases;
DELETE FROM Loans;
DELETE FROM Crops;
DELETE FROM Equipment;
DELETE FROM Farms;
DELETE FROM Fertilizer;
DELETE FROM Government_Schemes;
DELETE FROM Farmer_Phones;
DELETE FROM Farmers;

SELECT * FROM Farmers;
SELECT * FROM Farm_Crops;
SELECT COUNT(*) FROM Sales;
SELECT COUNT(*) FROM Fertilizer_Usage;
SELECT COUNT(*) FROM Pest_Diseases;
SELECT 
    f.farmer_id,
    f.name AS farmer_name,
    COUNT(DISTINCT fa.farm_id) AS total_farms,
    COUNT(DISTINCT fc.crop_id) AS total_crops,
    SUM(s.quantity * s.price_per_unit) AS total_sales_amount
FROM Farmers f
LEFT JOIN Farms fa ON f.farmer_id = fa.farmer_id
LEFT JOIN Farm_Crops fc ON fa.farm_id = fc.farm_id
LEFT JOIN Sales s ON fc.farm_crop_id = s.farm_crop_id
GROUP BY f.farmer_id;
SELECT 
    c.crop_name,
    SUM(s.quantity * s.price_per_unit) AS total_revenue
FROM Crops c
JOIN Farm_Crops fc ON c.crop_id = fc.crop_id
JOIN Sales s ON fc.farm_crop_id = s.farm_crop_id
GROUP BY c.crop_id
ORDER BY total_revenue DESC
LIMIT 1;
SELECT 
    f.name AS farmer_name,
    fc.season,
    SUM(fu.quantity) AS total_fertilizer_used
FROM Fertilizer_Usage fu
JOIN Farm_Crops fc ON fu.farm_crop_id = fc.farm_crop_id
JOIN Farms fa ON fc.farm_id = fa.farm_id
JOIN Farmers f ON fa.farmer_id = f.farmer_id
GROUP BY f.name, fc.season
HAVING SUM(fu.quantity) > 50;
SELECT 
    c.crop_name,
    p.name AS pest_name,
    f.name AS fertilizer_used,
    fu.date_applied
FROM Farm_Pest_Records pr
JOIN Pest_Diseases p ON pr.pest_id = p.pest_id
JOIN Farm_Crops fc ON pr.farm_crop_id = fc.farm_crop_id
JOIN Crops c ON fc.crop_id = c.crop_id
JOIN Fertilizer_Usage fu ON fu.farm_crop_id = fc.farm_crop_id
JOIN Fertilizer f ON fu.fertilizer_id = f.fertilizer_id;
SELECT 
    f.name AS farmer_name,
    c.crop_name,
    mp.price_per_unit
FROM Market_Price mp
JOIN Crops c ON mp.crop_id = c.crop_id
JOIN Farm_Crops fc ON c.crop_id = fc.crop_id
JOIN Farms fa ON fc.farm_id = fa.farm_id
JOIN Farmers f ON fa.farmer_id = f.farmer_id
WHERE mp.price_per_unit > (
    SELECT AVG(price_per_unit) FROM Market_Price
);
SELECT 
    fa.farm_id,
    ir.method,
    ir.water_used,
    w.rainfall
FROM Irrigation ir
JOIN Farms fa ON ir.farm_id = fa.farm_id
JOIN Weather_Data w ON ir.farm_id = w.farm_id AND ir.irrigation_date = w.date
WHERE w.rainfall < 10 AND ir.water_used > 50;
SELECT DISTINCT
    f.name,
    l.amount AS loan_amount
FROM Farmers f
JOIN Loans l ON f.farmer_id = l.farmer_id
LEFT JOIN Farms fa ON f.farmer_id = fa.farmer_id
LEFT JOIN Farm_Crops fc ON fa.farm_id = fc.farm_id
LEFT JOIN Sales s ON fc.farm_crop_id = s.farm_crop_id
WHERE s.sales_id IS NULL;
SELECT 
    c.crop_name,
    COUNT(fc.farm_id) AS number_of_farms
FROM Crops c
JOIN Farm_Crops fc ON c.crop_id = fc.crop_id
GROUP BY c.crop_id
HAVING COUNT(fc.farm_id) > 3;
SELECT 
    f.farmer_id,
    f.name,
    COUNT(DISTINCT fa.farm_id) AS total_farms,
    COUNT(DISTINCT fc.crop_id) AS total_crops,
    SUM(s.quantity * s.price_per_unit) AS total_sales
FROM Farmers f
LEFT JOIN Farms fa ON f.farmer_id = fa.farmer_id
LEFT JOIN Farm_Crops fc ON fa.farm_id = fc.farm_id
LEFT JOIN Sales s ON fc.farm_crop_id = s.farm_crop_id
GROUP BY f.farmer_id;
SELECT 
    c.crop_name,
    SUM(s.quantity * s.price_per_unit) AS revenue
FROM Crops c
JOIN Farm_Crops fc ON c.crop_id = fc.crop_id
JOIN Sales s ON fc.farm_crop_id = s.farm_crop_id
GROUP BY c.crop_id
ORDER BY revenue DESC
LIMIT 1;
SELECT 
    f.name,
    fc.year,
    SUM(fu.quantity) AS total_fertilizer_used
FROM Fertilizer_Usage fu
JOIN Farm_Crops fc ON fu.farm_crop_id = fc.farm_crop_id
JOIN Farms fa ON fc.farm_id = fa.farm_id
JOIN Farmers f ON fa.farmer_id = f.farmer_id
GROUP BY f.name, fc.year
HAVING SUM(fu.quantity) > 100;
SELECT 
    c.crop_name,
    p.name AS pest_name,
    fu.quantity AS fertilizer_used,
    fu.date_applied
FROM Farm_Pest_Records pr
JOIN Pest_Diseases p ON pr.pest_id = p.pest_id
JOIN Farm_Crops fc ON pr.farm_crop_id = fc.farm_crop_id
JOIN Crops c ON fc.crop_id = c.crop_id
JOIN Fertilizer_Usage fu ON fc.farm_crop_id = fu.farm_crop_id;
SELECT 
    f.name,
    c.crop_name,
    mp.price_per_unit
FROM Market_Price mp
JOIN Crops c ON mp.crop_id = c.crop_id
JOIN Farm_Crops fc ON c.crop_id = fc.crop_id
JOIN Farms fa ON fc.farm_id = fa.farm_id
JOIN Farmers f ON fa.farmer_id = f.farmer_id
WHERE mp.price_per_unit > (
    SELECT AVG(price_per_unit) FROM Market_Price
);
SELECT 
    fa.farm_id,
    w.rainfall,
    ir.water_used,
    ir.method
FROM Farms fa
JOIN Weather_Data w ON fa.farm_id = w.farm_id
JOIN Irrigation ir ON fa.farm_id = ir.farm_id 
    AND w.date = ir.irrigation_date
WHERE w.rainfall < 20 
  AND ir.water_used > 60;
  SELECT DISTINCT
    f.name,
    l.amount AS loan_amount
FROM Farmers f
JOIN Loans l ON f.farmer_id = l.farmer_id
LEFT JOIN Farms fa ON f.farmer_id = fa.farmer_id
LEFT JOIN Farm_Crops fc ON fa.farm_id = fc.farm_id
LEFT JOIN Sales s ON fc.farm_crop_id = s.farm_crop_id
WHERE s.sales_id IS NULL;
SELECT 
    f.name,
    SUM(fa.size) AS total_land_area,
    COUNT(DISTINCT fa.soil_type) AS unique_soil_types
FROM Farmers f
JOIN Farms fa ON f.farmer_id = fa.farmer_id
GROUP BY f.farmer_id;
SELECT 
    e.name,
    COUNT(a.farm_id) AS total_farms_used
FROM Equipment e
JOIN Equipment_Allocation a ON e.equipment_id = a.equipment_id
GROUP BY e.equipment_id
HAVING total_farms_used > 5;
SELECT 
    c.crop_name,
    COUNT(DISTINCT fc.season) AS seasons,
    COUNT(DISTINCT fa.location) AS locations
FROM Crops c
JOIN Farm_Crops fc ON c.crop_id = fc.crop_id
JOIN Farms fa ON fc.farm_id = fa.farm_id
GROUP BY c.crop_id
HAVING seasons > 1 AND locations > 1;
SELECT DISTINCT
    f.name
FROM Farmers f
JOIN Insurance i ON f.farmer_id = i.farmer_id
JOIN Loans l ON f.farmer_id = l.farmer_id
JOIN Farms fa ON f.farmer_id = fa.farmer_id
JOIN Farm_Crops fc ON fa.farm_id = fc.farm_id
JOIN Sales s ON fc.farm_crop_id = s.farm_crop_id;
SELECT 
    fa.farm_id,
    sd.ph_level,
    sd.nitrogen,
    sd.potassium
FROM Soil_Data sd
JOIN Farms fa ON sd.farm_id = fa.farm_id
WHERE sd.nitrogen < 20 AND sd.potassium < 15;
SELECT 
    c.crop_name,
    AVG(f.price) AS avg_fertilizer_cost
FROM Crops c
JOIN Farm_Crops fc ON c.crop_id = fc.crop_id
JOIN Fertilizer_Usage fu ON fc.farm_crop_id = fu.farm_crop_id
JOIN Fertilizer f ON fu.fertilizer_id = f.fertilizer_id
GROUP BY c.crop_id;
CREATE VIEW Farmer_Summary AS
SELECT 
    f.farmer_id,
    f.name,
    COUNT(DISTINCT fa.farm_id) AS total_farms,
    SUM(fa.size) AS total_land_area,
    COUNT(DISTINCT fc.crop_id) AS total_crops_grown
FROM Farmers f
LEFT JOIN Farms fa ON f.farmer_id = fa.farmer_id
LEFT JOIN Farm_Crops fc ON fa.farm_id = fc.farm_id
GROUP BY f.farmer_id;
CREATE VIEW Crop_Revenue AS
SELECT 
    c.crop_name,
    SUM(s.quantity * s.price_per_unit) AS total_revenue
FROM Crops c
JOIN Farm_Crops fc ON c.crop_id = fc.crop_id
JOIN Sales s ON fc.farm_crop_id = s.farm_crop_id
GROUP BY c.crop_id;
CREATE VIEW Loan_Overview AS
SELECT 
    f.name AS farmer_name,
    l.amount,
    l.bank_name,
    l.issue_date,
    l.due_date,
    l.status
FROM Loans l
JOIN Farmers f ON l.farmer_id = f.farmer_id;
CREATE VIEW Fertilizer_Usage_Summary AS
SELECT 
    f.name AS fertilizer_name,
    SUM(fu.quantity) AS total_used
FROM Fertilizer f
JOIN Fertilizer_Usage fu ON f.fertilizer_id = fu.fertilizer_id
GROUP BY f.fertilizer_id;
CREATE VIEW Weather_Irrigation_View AS
SELECT 
    fa.farm_id,
    w.date,
    w.rainfall,
    w.temperature,
    ir.water_used,
    ir.method AS irrigation_method
FROM Weather_Data w
JOIN Irrigation ir 
    ON w.farm_id = ir.farm_id AND w.date = ir.irrigation_date
JOIN Farms fa ON w.farm_id = fa.farm_id;
CREATE VIEW Market_Trend_View AS
SELECT 
    c.crop_name,
    mp.date,
    mp.price_per_unit,
    mp.market_location
FROM Crops c
JOIN Market_Price mp ON c.crop_id = mp.crop_id
ORDER BY c.crop_name, mp.date;
CREATE VIEW Insurance_Summary AS
SELECT 
    i.policy_number,
    f.name AS farmer_name,
    c.crop_name,
    i.coverage_amount,
    i.start_date,
    i.end_date
FROM Insurance i
JOIN Farmers f ON i.farmer_id = f.farmer_id
JOIN Crops c ON i.crop_id = c.crop_id;
CREATE VIEW Equipment_Usage_View AS
SELECT 
    e.name AS equipment_name,
    fa.location AS farm_location,
    ea.start_date,
    ea.end_date,
    e.type,
    e.cost
FROM Equipment_Allocation ea
JOIN Equipment e ON ea.equipment_id = e.equipment_id
JOIN Farms fa ON ea.farm_id = fa.farm_id;
CREATE TABLE IF NOT EXISTS Admins (
    admin_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);
INSERT INTO Admins (name, email, password)
VALUES (
    'Super Admin',
    'admin@gmail.com',
    'pbkdf2:sha256:260000$UYy7Mj5u1$65f38d5b1ae07a23d77f5a67f18f1abf52f22f1e5284a20f0a1b1fcf04e3f8e0'
);
SELECT * FROM Admins;

UPDATE Admins
SET password = 'scrypt:32768:8:1$VIKKaNZwwVKx2bR6$c75ed9d0fe04576cb5dc53431e86d16eb5a3f129583a2a5eafbefd66a67b66a032898b6200633fc115e3261a29b7ad24052fd3d04b530875fc8ca6588f3434e8'

WHERE email = 'admin@gmail.com';

CREATE TABLE IF NOT EXISTS User_Accounts (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    farmer_name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(255)
);
CREATE TABLE IF NOT EXISTS User_Accounts (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    farmer_name VARCHAR(150),
    email VARCHAR(150) UNIQUE,
    password VARCHAR(255),
    farmer_id INT NOT NULL
);

INSERT INTO User_Accounts (farmer_name, email, password)
VALUES ('Raju Ahmed', 'raju@gmail.com',
'scrypt:32768:8:1$VIKKaNZwwVKx2bR6$c75ed9d0fe04576cb5dc53431e86d16eb5a3f129583a2a5eafbefd66a67b66a032898b6200633fc115e3261a29b7ad24052fd3d04b530875fc8ca6588f3434e8');


DESC User_Accounts;
ALTER TABLE User_Accounts
ADD COLUMN farmer_id INT NULL;
ALTER TABLE User_Accounts
ADD CONSTRAINT fk_user_farmer
FOREIGN KEY (farmer_id) REFERENCES Farmers(farmer_id);

DROP TABLE IF EXISTS User_Accounts;

CREATE TABLE User_Accounts (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    farmer_name VARCHAR(150),
    email VARCHAR(150) UNIQUE,
    password VARCHAR(255),
    farmer_id INT NULL,
    FOREIGN KEY (farmer_id) REFERENCES Farmers(farmer_id)
);
SELECT * FROM Farmers WHERE name = 'Raju Ahmed';
INSERT INTO User_Accounts (farmer_name, email, password, farmer_id)
VALUES (
    'Raju Ahmed',
    'raju@gmail.com',
    'scrypt:your-hash-here',
    11
);



CREATE TABLE Labor (
    labor_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150),
    username VARCHAR(100) UNIQUE,
    password VARCHAR(255)
);
CREATE TABLE Labor_Tasks (
    task_id INT AUTO_INCREMENT PRIMARY KEY,
    labor_id INT,
    task_name VARCHAR(200),
    farm VARCHAR(200),
    date DATE,
    status VARCHAR(50),
    FOREIGN KEY (labor_id) REFERENCES Labor(labor_id)

);
DESC Labor_Tasks;

DESC User_Accounts;
DESC Users;
show tables;
DESC Farmers;
ALTER TABLE Farmers ADD COLUMN email VARCHAR(100);

ALTER TABLE Farmers ADD COLUMN phone VARCHAR(20);
ALTER TABLE Farmers ADD COLUMN address VARCHAR(255);
SELECT * FROM Equipment;
DESC Farms;
DESC Crops;



