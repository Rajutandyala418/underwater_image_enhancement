
-- Create database
CREATE DATABASE IF NOT EXISTS bus_booking;
USE bus_booking;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    password VARCHAR(255)
);

-- Bookings table
CREATE TABLE IF NOT EXISTS bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    journey_date DATE,
    from_location VARCHAR(100),
    to_location VARCHAR(100),
    seat_type VARCHAR(20),
    seat_number VARCHAR(10),
    passenger_name VARCHAR(100),
    age INT,
    gender VARCHAR(10),
    email VARCHAR(100),
    mobile VARCHAR(20),
    coupon_applied VARCHAR(50),
    amount DECIMAL(10,2),
    payment_status VARCHAR(20),
    FOREIGN KEY (user_id) REFERENCES users(id)
);
