-- Database schema for the Real Estate Management System
-- Based on the columns used by the supplied Python code.
-- Review against your original MySQL database before running.

CREATE DATABASE IF NOT EXISTS REAL_ESTATE;
USE REAL_ESTATE;

CREATE TABLE IF NOT EXISTS user (
    UID INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    uphno VARCHAR(15),
    uemail VARCHAR(50),
    upassword CHAR(4)
);

CREATE TABLE IF NOT EXISTS plot (
    PLOTID INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    area FLOAT,
    cost FLOAT,
    place VARCHAR(150),
    oname VARCHAR(50),
    username VARCHAR(50),
    uphno VARCHAR(15),
    uemail VARCHAR(50),
    route VARCHAR(100),
    landmark VARCHAR(150),
    well INT,
    roadside INT,
    econnection INT
);

CREATE TABLE IF NOT EXISTS house (
    HOUSEID INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    area FLOAT,
    bhk INT,
    sqfeet FLOAT,
    storey INT,
    cost FLOAT,
    place VARCHAR(150),
    oname VARCHAR(50),
    username VARCHAR(50),
    uphno VARCHAR(15),
    uemail VARCHAR(50),
    route VARCHAR(100),
    landmark VARCHAR(150),
    well INT,
    econnection INT,
    roadside INT
);
