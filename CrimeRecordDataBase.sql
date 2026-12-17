CREATE DATABASE CrimeRecordDB;
USE CrimeRecordDB;

CREATE TABLE Cases (
    case_id INT AUTO_INCREMENT PRIMARY KEY,
    crime_type VARCHAR(100),
    legal_status VARCHAR(50),
    date_opened DATE,
    date_closed DATE,
    hearing_date DATE,
    judge_name VARCHAR(100),
    outcome TEXT,
    notes TEXT,
    UNIQUE INDEX unique_case (crime_type, date_opened, judge_name)
);

ALTER TABLE Cases 
MODIFY date_closed DATE NULL;



CREATE TABLE Criminals (
    criminal_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    date_of_birth DATE,
    gender VARCHAR(10),
    address TEXT,
    UNIQUE INDEX unique_criminal (name, date_of_birth)
);

CREATE TABLE Criminal_Case (
    id INT AUTO_INCREMENT PRIMARY KEY,
    criminal_id INT,
    case_id INT,
    role VARCHAR(100),
    FOREIGN KEY (criminal_id) REFERENCES Criminals(criminal_id),
    FOREIGN KEY (case_id) REFERENCES Cases(case_id),
    UNIQUE INDEX unique_criminal_case (criminal_id, case_id)
);

CREATE TABLE Officers (
    officer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    position VARCHAR(50),
    department VARCHAR(100),
    contact_info VARCHAR(100),
    UNIQUE INDEX unique_officer (name, department)
);

CREATE TABLE Arrest (
    arrest_id INT AUTO_INCREMENT PRIMARY KEY,
    criminal_id INT,
    officer_id INT,
    arrested_date DATE,
    location VARCHAR(200),
    charges TEXT,
    FOREIGN KEY (criminal_id) REFERENCES Criminals(criminal_id),
    FOREIGN KEY (officer_id) REFERENCES Officers(officer_id),
    UNIQUE INDEX unique_arrest (criminal_id, officer_id, arrested_date)
);

CREATE TABLE Case_Handle (
    id INT AUTO_INCREMENT PRIMARY KEY,
    case_id INT,
    officer_id INT,
    assignment_role VARCHAR(100),
    date_assignment DATE,
    FOREIGN KEY (case_id) REFERENCES Cases(case_id),
    FOREIGN KEY (officer_id) REFERENCES Officers(officer_id),
    UNIQUE INDEX unique_case_handle (case_id, officer_id, assignment_role)
);

CREATE TABLE Evidence (
    evidence_id INT AUTO_INCREMENT PRIMARY KEY,
    case_id INT,
    type VARCHAR(100),
    date_collected DATE,
    FOREIGN KEY (case_id) REFERENCES Cases(case_id),
    UNIQUE INDEX unique_evidence (case_id, type, date_collected)
);

