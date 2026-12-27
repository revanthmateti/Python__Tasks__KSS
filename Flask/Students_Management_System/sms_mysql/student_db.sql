-- Run this script in MySQL Workbench before starting StudentHub.
CREATE DATABASE IF NOT EXISTS student_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE student_db;

-- The Flask application creates this table automatically at startup.
-- You can also run this CREATE TABLE statement manually if preferred.
CREATE TABLE IF NOT EXISTS students (
  id INT NOT NULL AUTO_INCREMENT,
  name VARCHAR(80) NOT NULL,
  age INT NOT NULL,
  department VARCHAR(80) NOT NULL,
  gender VARCHAR(30) NOT NULL,
  PRIMARY KEY (id)
);
