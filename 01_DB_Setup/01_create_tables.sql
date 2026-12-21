-- Project: RegulaDB
-- 01_create_tables.sql
-- Create all seven tables in dependency order.

USE regula_db;

-- 1. Product Category
CREATE TABLE `product_category` (
    `CategoryID` INT UNSIGNED NOT NULL AUTO_INCREMENT,
    `CategoryName` VARCHAR(45) NOT NULL,
    `Description` VARCHAR(45) DEFAULT NULL,
    PRIMARY KEY (`CategoryID`),
    UNIQUE KEY `uq_category_name` (`CategoryName`)
) ENGINE=InnoDB;

-- 2. Manufacturer
CREATE TABLE `manufacturer` (
    `ManufacturerID` INT UNSIGNED NOT NULL AUTO_INCREMENT,
    `ManufacturerName` VARCHAR(50) NOT NULL,
    `Country` VARCHAR(50) NOT NULL,
    `State` VARCHAR(50) DEFAULT NULL,
    `City` VARCHAR(50) DEFAULT NULL,
    `ContactEmail` VARCHAR(50) DEFAULT NULL,
    `Website` VARCHAR(50) DEFAULT NULL,
    PRIMARY KEY (`ManufacturerID`)
) ENGINE=InnoDB;

-- 3. Product
CREATE TABLE `product` (
    `ProductID` INT UNSIGNED NOT NULL AUTO_INCREMENT,
    `CategoryID` INT UNSIGNED NOT NULL,
    `ManufacturerID` INT UNSIGNED NOT NULL,
    `ProductName` VARCHAR(45) NOT NULL,
    `BrandName` VARCHAR(45) DEFAULT NULL,
    `ProductDescription` TEXT,
    `ProductStatus` VARCHAR(45) NOT NULL,
    `MarketEntryDate` DATE DEFAULT NULL,
    PRIMARY KEY (`ProductID`),
    KEY `idx_product_category` (`CategoryID`),
    KEY `idx_product_manufacturer` (`ManufacturerID`),
    CONSTRAINT `fk_product_category`
        FOREIGN KEY (`CategoryID`)
        REFERENCES `product_category` (`CategoryID`)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT `fk_product_manufacturer`
        FOREIGN KEY (`ManufacturerID`)
        REFERENCES `manufacturer` (`ManufacturerID`)
        ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;

-- 4. Regulatory Submission
CREATE TABLE `regulatory_submission` (
    `SubmissionID` INT UNSIGNED NOT NULL AUTO_INCREMENT,
    `ApplicantManufacturerID` INT UNSIGNED NOT NULL,
    `ProductID` INT UNSIGNED NOT NULL,
    `ApplicationNumber` VARCHAR(45) NOT NULL,
    `SubmissionType` VARCHAR(45) NOT NULL,
    `SubmissionDate` DATE NOT NULL,
    `SubmissionStatus` VARCHAR(45) NOT NULL,
    `ReferenceNumber` VARCHAR(45) DEFAULT NULL,
    PRIMARY KEY (`SubmissionID`),
    KEY `idx_submission_manufacturer` (`ApplicantManufacturerID`),
    KEY `idx_submission_product` (`ProductID`),
    CONSTRAINT `fk_submission_manufacturer`
        FOREIGN KEY (`ApplicantManufacturerID`)
        REFERENCES `manufacturer` (`ManufacturerID`)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT `fk_submission_product`
        FOREIGN KEY (`ProductID`)
        REFERENCES `product` (`ProductID`)
        ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;

-- 5. Regulatory Decision
CREATE TABLE `regulatory_decision` (
    `DecisionID` INT UNSIGNED NOT NULL AUTO_INCREMENT,
    `SubmissionID` INT UNSIGNED NOT NULL,
    `DecisionType` VARCHAR(45) NOT NULL,
    `DecisionDate` DATE NOT NULL,
    `DecisionSummary` VARCHAR(500) DEFAULT NULL,
    PRIMARY KEY (`DecisionID`),
    KEY `idx_decision_submission` (`SubmissionID`),
    CONSTRAINT `fk_decision_submission`
        FOREIGN KEY (`SubmissionID`)
        REFERENCES `regulatory_submission` (`SubmissionID`)
        ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;

-- 6. Safety Event
CREATE TABLE `safety_event` (
    `EventID` INT UNSIGNED NOT NULL AUTO_INCREMENT,
    `ProductID` INT UNSIGNED NOT NULL,
    `EventDate` DATE NOT NULL,
    `EventType` VARCHAR(45) NOT NULL,
    `Severity` VARCHAR(45) NOT NULL,
    `Description` TEXT NOT NULL,
    `ReportSource` VARCHAR(45) NOT NULL,
    `SourceReportID` VARCHAR(45) DEFAULT NULL,
    PRIMARY KEY (`EventID`),
    KEY `idx_safety_event_product` (`ProductID`),
    CONSTRAINT `fk_safety_event_product`
        FOREIGN KEY (`ProductID`)
        REFERENCES `product` (`ProductID`)
        ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;

-- 7. Recall
CREATE TABLE `recall` (
    `RecallID` INT UNSIGNED NOT NULL AUTO_INCREMENT,
    `ProductID` INT UNSIGNED NOT NULL,
    `RecallDate` DATE NOT NULL,
    `RecallClass` VARCHAR(45) NOT NULL,
    `RecallReason` TEXT NOT NULL,
    `RecallStatus` VARCHAR(45) NOT NULL,
    `ResolutionDate` DATE DEFAULT NULL,
    PRIMARY KEY (`RecallID`),
    KEY `idx_recall_product` (`ProductID`),
    CONSTRAINT `fk_recall_product`
        FOREIGN KEY (`ProductID`)
        REFERENCES `product` (`ProductID`)
        ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;
