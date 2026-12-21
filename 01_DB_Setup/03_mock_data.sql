-- RegulaDB: combined fictional mock data
-- Complete one-time seed dataset combining baseline and supplemental fictional tuples.
-- Each of the seven tables is populated by exactly one INSERT statement.
-- All names, identifiers, dates, submissions, safety events, and recalls are fictional.
-- This is educational test data, not official regulatory data.
-- Run once against the regula_db schema after 01_create_tables.sql.

USE `regula_db`;
START TRANSACTION;

-- 1. Product_Category: 15 rows
INSERT INTO `product_category` (`CategoryID`, `CategoryName`, `Description`) VALUES
(1, 'Prescription Medication', 'Fictional prescription drug products'),
(2, 'Over-the-Counter Medication', 'Fictional nonprescription drug products'),
(3, 'Medical Device', 'Fictional general medical devices'),
(4, 'Diagnostic Test', 'Fictional diagnostic and testing products'),
(5, 'Dermatology Product', 'Fictional skin-care and dermatology products'),
(6, 'Dental Product', 'Fictional dental-care products'),
(7, 'Ophthalmic Product', 'Fictional eye-care products'),
(8, 'Respiratory Product', 'Fictional respiratory-care products'),
(9, 'Vaccination Product', 'Fictional vaccine-related products'),
(10, 'Nutritional Product', 'Fictional nutritional products'),
(11, 'Surgical Supply', 'Fictional surgical supplies'),
(12, 'Laboratory Reagent', 'Fictional laboratory reagents'),
(13, 'Patient Monitoring', 'Fictional patient-monitoring products'),
(14, 'Wound Care', 'Fictional wound-care products'),
(15, 'Mobility Aid', 'Fictional mobility-support products');

-- 2. Manufacturer: 19 rows
INSERT INTO `manufacturer`
(`ManufacturerID`, `ManufacturerName`, `Country`, `State`, `City`, `ContactEmail`, `Website`) VALUES
(1, 'Northstar Therapeutics', 'United States', 'Illinois', 'Chicago', 'contact@northstar.example', 'https://northstar.example'),
(2, 'Blue River Medical', 'United States', 'Minnesota', 'Minneapolis', 'info@blueriver.example', 'https://blueriver.example'),
(3, 'Cedar Labs', 'Canada', 'Ontario', 'Toronto', 'hello@cedarlabs.example', 'https://cedarlabs.example'),
(4, 'Summit Diagnostics', 'United States', 'Colorado', 'Denver', 'support@summitdx.example', 'https://summitdx.example'),
(5, 'Harbor Health Products', 'United States', 'Massachusetts', 'Boston', 'contact@harborhealth.example', 'https://harborhealth.example'),
(6, 'Orchid Biologics', 'United States', 'California', 'San Diego', 'info@orchidbio.example', 'https://orchidbio.example'),
(7, 'Pioneer Dental Systems', 'United States', 'Michigan', 'Ann Arbor', 'service@pioneerdental.example', 'https://pioneerdental.example'),
(8, 'Clearview Optics', 'United States', 'Washington', 'Seattle', 'contact@clearviewoptics.example', 'https://clearviewoptics.example'),
(9, 'Evergreen Respiratory', 'United States', 'Oregon', 'Portland', 'help@evergreenresp.example', 'https://evergreenresp.example'),
(10, 'Atlas Nutrition Science', 'United States', 'Texas', 'Austin', 'info@atlasnutrition.example', 'https://atlasnutrition.example'),
(11, 'Sterling Surgical Supply', 'United States', 'New Jersey', 'Newark', 'orders@sterlingsurgical.example', 'https://sterlingsurgical.example'),
(12, 'Meridian Reagents', 'United Kingdom', NULL, 'Manchester', 'lab@meridianreagents.example', 'https://meridianreagents.example'),
(13, 'PulseTrack Technologies', 'United States', 'Arizona', 'Phoenix', 'support@pulsetrack.example', 'https://pulsetrack.example'),
(14, 'Kindred Wound Care', 'United States', 'Ohio', 'Columbus', 'care@kindredwound.example', 'https://kindredwound.example'),
(15, 'Pathway Mobility', 'United States', 'Pennsylvania', 'Pittsburgh', 'info@pathwaymobility.example', 'https://pathwaymobility.example'),
(16, 'ClearPath Medical', 'United States', 'Wisconsin', 'Madison', 'contact@clearpathmed.example', 'https://clearpathmed.example'),
(17, 'Asterion Diagnostics', 'United States', 'North Carolina', 'Raleigh', 'info@asteriondx.example', 'https://asteriondx.example'),
(18, 'Vitalis Therapeutics', 'Canada', 'British Columbia', 'Vancouver', 'hello@vitalisthera.example', 'https://vitalisthera.example'),
(19, 'Keystone Surgical Technologies', 'United States', 'Pennsylvania', 'Philadelphia', 'support@keystonesurg.example', 'https://keystonesurg.example');

-- 3. Product: 30 rows
INSERT INTO `product`
(`ProductID`, `ProductName`, `BrandName`, `CategoryID`, `ManufacturerID`, `ProductDescription`, `ProductStatus`, `MarketEntryDate`) VALUES
(1, 'Cardioval Tablets', 'Cardioval', 1, 1, 'Fictional medicine used in a classroom medication-safety scenario.', 'Active', '2022-03-15'),
(2, 'Relieva Pain Tablets', 'Relieva', 2, 5, 'Fictional over-the-counter pain-relief product.', 'Active', '2021-06-01'),
(3, 'FlexiPulse Monitor', 'FlexiPulse', 3, 2, 'Fictional portable physiological monitoring device.', 'Active', '2023-01-20'),
(4, 'QuickCheck Glucose Kit', 'QuickCheck', 4, 4, 'Fictional home diagnostic testing kit.', 'Active', '2022-09-12'),
(5, 'Dermacalm Cream', 'Dermacalm', 5, 5, 'Fictional topical dermatology cream.', 'Under Review', '2024-02-10'),
(6, 'BrightSmile Rinse', 'BrightSmile', 6, 7, 'Fictional oral-care rinse for a dental-use scenario.', 'Active', '2020-11-05'),
(7, 'ClearSight Drops', 'ClearSight', 7, 8, 'Fictional ophthalmic drops for classroom testing.', 'Active', '2023-07-18'),
(8, 'AirEase Inhaler', 'AirEase', 8, 9, 'Fictional respiratory inhaler product.', 'Active', '2021-04-22'),
(9, 'Immunava Vaccine', 'Immunava', 9, 6, 'Fictional vaccine example for relational database practice.', 'Under Review', '2025-01-08'),
(10, 'NutriCore Powder', 'NutriCore', 10, 10, 'Fictional nutritional powder product.', 'Active', '2022-05-30'),
(11, 'SterileGuard Pack', 'SterileGuard', 11, 11, 'Fictional sterile surgical supply pack.', 'Active', '2020-08-14'),
(12, 'LabSure Reagent A', 'LabSure', 12, 12, 'Fictional laboratory reagent for diagnostic workflows.', 'Discontinued', '2019-12-02'),
(13, 'PulseTrack Patch', 'PulseTrack', 13, 13, 'Fictional wearable patient-monitoring patch.', 'Active', '2024-04-16'),
(14, 'HealFast Dressing', 'HealFast', 14, 14, 'Fictional wound dressing product.', 'Active', '2023-10-09'),
(15, 'MoveWell Walker', 'MoveWell', 15, 15, 'Fictional adjustable mobility aid.', 'Discontinued', '2018-05-21'),
(16, 'HarborDerm Barrier Cream', 'HarborDerm', 5, 5, 'Fictional barrier cream included in a dermatology quality-monitoring scenario.', 'Under Review', '2023-05-15'),
(17, 'Relieva Rapid Relief Gel', 'Relieva', 2, 5, 'Fictional topical over-the-counter pain-relief product.', 'Active', '2022-09-01'),
(18, 'HarborCare Antiseptic Wash', 'HarborCare', 14, 5, 'Fictional wound-cleansing product for routine care scenarios.', 'Active', '2024-03-12'),
(19, 'BlueRiver CardioSense Monitor', 'CardioSense', 13, 2, 'Fictional wearable cardiac monitoring device.', 'Under Review', '2023-08-20'),
(20, 'BlueRiver Portable ECG Recorder', 'RiverECG', 3, 2, 'Fictional portable electrocardiogram recording device.', 'Active', '2024-06-10'),
(21, 'PulseTrack Pro Patch', 'PulseTrack Pro', 13, 13, 'Fictional next-generation wearable patient-monitoring patch.', 'Under Review', '2024-02-01'),
(22, 'PulseTrack Home Hub', 'PulseTrack Hub', 3, 13, 'Fictional home data hub for connected monitoring devices.', 'Active', '2023-11-18'),
(23, 'ClearPath Glucose Reader', 'ClearPath One', 4, 16, 'Fictional home glucose-reading device for diagnostic testing scenarios.', 'Active', '2024-01-15'),
(24, 'ClearPath Vision Scanner', 'ClearPath Vision', 7, 16, 'Fictional handheld ophthalmic screening device.', 'Active', '2024-09-05'),
(25, 'Asterion Respiratory Panel', 'Asterion Respira', 4, 17, 'Fictional diagnostic panel for respiratory screening scenarios.', 'Under Review', '2023-10-10'),
(26, 'Asterion Allergy Test Kit', 'Asterion AllerCheck', 4, 17, 'Fictional home allergy diagnostic test kit.', 'Active', '2024-05-22'),
(27, 'Vitalis ImmuneCare Capsules', 'Vitalis ImmuneCare', 1, 18, 'Fictional prescription product used in a regulatory and recall scenario.', 'Active', '2022-04-18'),
(28, 'Vitalis Dermal Repair Ointment', 'Vitalis Dermal', 5, 18, 'Fictional topical product for skin-repair scenarios.', 'Active', '2023-07-07'),
(29, 'Keystone Sterile Closure Kit', 'Keystone Closure', 11, 19, 'Fictional sterile surgical closure kit.', 'Under Review', '2021-12-01'),
(30, 'Keystone Surgical Irrigation Set', 'Keystone Irrigation', 11, 19, 'Fictional sterile irrigation supply for procedural-use scenarios.', 'Active', '2022-06-14');

-- 4. Regulatory_Submission: 30 rows
INSERT INTO `regulatory_submission`
(`SubmissionID`, `ProductID`, `ApplicantManufacturerID`, `ApplicationNumber`, `SubmissionType`, `SubmissionDate`, `SubmissionStatus`, `ReferenceNumber`) VALUES
(1, 1, 1, 'APP-1001', 'New Application', '2021-11-10', 'Completed', 'REF-7001'),
(2, 2, 5, 'APP-1002', 'Labeling Update', '2022-02-14', 'Completed', 'REF-7002'),
(3, 3, 2, 'APP-1003', 'Device Notification', '2022-08-05', 'Completed', 'REF-7003'),
(4, 4, 4, 'APP-1004', 'Device Notification', '2022-10-17', 'Completed', 'REF-7004'),
(5, 5, 5, 'APP-1005', 'New Application', '2023-12-01', 'Under Review', 'REF-7005'),
(6, 6, 7, 'APP-1006', 'Labeling Update', '2020-07-22', 'Completed', 'REF-7006'),
(7, 7, 8, 'APP-1007', 'Device Notification', '2023-03-09', 'Completed', 'REF-7007'),
(8, 8, 9, 'APP-1008', 'Labeling Update', '2021-02-16', 'Completed', 'REF-7008'),
(9, 9, 6, 'APP-1009', 'New Application', '2024-08-19', 'Under Review', 'REF-7009'),
(10, 10, 10, 'APP-1010', 'Facility Information Update', '2022-04-11', 'Completed', 'REF-7010'),
(11, 11, 11, 'APP-1011', 'Device Notification', '2020-05-28', 'Completed', 'REF-7011'),
(12, 12, 12, 'APP-1012', 'Manufacturing Change', '2019-09-30', 'Closed', 'REF-7012'),
(13, 13, 13, 'APP-1013', 'Device Notification', '2024-01-25', 'Completed', 'REF-7013'),
(14, 14, 14, 'APP-1014', 'Labeling Update', '2023-06-13', 'Completed', 'REF-7014'),
(15, 15, 15, 'APP-1015', 'Device Notification', '2018-02-06', 'Closed', 'REF-7015'),
(16, 16, 5, 'APP-1016', 'Manufacturing Change', '2023-04-03', 'Under Review', 'REF-7016'),
(17, 17, 5, 'APP-1017', 'New Application', '2022-06-14', 'Completed', 'REF-7017'),
(18, 18, 5, 'APP-1018', 'Labeling Update', '2024-01-10', 'Completed', 'REF-7018'),
(19, 19, 2, 'APP-1019', 'Device Notification', '2023-06-12', 'Under Review', 'REF-7019'),
(20, 20, 2, 'APP-1020', 'Device Notification', '2024-03-01', 'Completed', 'REF-7020'),
(21, 21, 13, 'APP-1021', 'Device Notification', '2024-01-08', 'Under Review', 'REF-7021'),
(22, 22, 13, 'APP-1022', 'Manufacturing Change', '2023-09-05', 'Completed', 'REF-7022'),
(23, 23, 16, 'APP-1023', 'New Application', '2023-11-20', 'Completed', 'REF-7023'),
(24, 24, 16, 'APP-1024', 'Device Notification', '2024-07-15', 'Completed', 'REF-7024'),
(25, 25, 17, 'APP-1025', 'New Application', '2023-08-01', 'Under Review', 'REF-7025'),
(26, 26, 17, 'APP-1026', 'Labeling Update', '2024-03-18', 'Closed', 'REF-7026'),
(27, 27, 18, 'APP-1027', 'New Application', '2021-12-10', 'Completed', 'REF-7027'),
(28, 28, 18, 'APP-1028', 'Manufacturing Change', '2023-05-01', 'Completed', 'REF-7028'),
(29, 29, 19, 'APP-1029', 'Device Notification', '2021-09-15', 'Under Review', 'REF-7029'),
(30, 30, 19, 'APP-1030', 'Manufacturing Change', '2022-03-02', 'Completed', 'REF-7030');

-- 5. Regulatory_Decision: 30 rows
INSERT INTO `regulatory_decision`
(`DecisionID`, `SubmissionID`, `DecisionType`, `DecisionDate`, `DecisionSummary`) VALUES
(1, 1, 'Accepted', '2022-02-10', 'Fictional classroom decision record: submission accepted.'),
(2, 2, 'Accepted', '2022-04-01', 'Fictional classroom decision record: labeling update accepted.'),
(3, 3, 'Cleared', '2022-10-14', 'Fictional classroom decision record: device notification cleared.'),
(4, 4, 'Cleared', '2023-01-12', 'Fictional classroom decision record: diagnostic kit notification cleared.'),
(5, 5, 'Pending', '2024-01-15', 'Fictional status snapshot: review remains pending.'),
(6, 6, 'Accepted', '2020-09-03', 'Fictional classroom decision record: labeling update accepted.'),
(7, 7, 'Cleared', '2023-06-20', 'Fictional classroom decision record: device notification cleared.'),
(8, 8, 'Accepted', '2021-05-19', 'Fictional classroom decision record: labeling update accepted.'),
(9, 9, 'Pending', '2025-02-03', 'Fictional status snapshot: review remains pending.'),
(10, 10, 'Accepted', '2022-06-07', 'Fictional classroom decision record: update accepted.'),
(11, 11, 'Cleared', '2020-08-31', 'Fictional classroom decision record: surgical supply notification cleared.'),
(12, 12, 'Closed', '2020-01-20', 'Fictional classroom decision record: submission closed.'),
(13, 13, 'Cleared', '2024-04-08', 'Fictional classroom decision record: monitoring patch notification cleared.'),
(14, 14, 'Accepted', '2023-08-02', 'Fictional classroom decision record: labeling update accepted.'),
(15, 15, 'Closed', '2018-04-16', 'Fictional classroom decision record: notification record closed.'),
(16, 16, 'Pending', '2024-02-12', 'Fictional status snapshot: manufacturing change remains under review.'),
(17, 17, 'Accepted', '2022-08-22', 'Fictional classroom decision record: application accepted.'),
(18, 18, 'Accepted', '2024-03-05', 'Fictional classroom decision record: labeling update accepted.'),
(19, 19, 'Pending', '2024-01-30', 'Fictional status snapshot: device notification review remains pending.'),
(20, 20, 'Cleared', '2024-05-16', 'Fictional classroom decision record: device notification cleared.'),
(21, 21, 'Pending', '2025-01-17', 'Fictional status snapshot: device notification review remains pending.'),
(22, 22, 'Cleared', '2023-11-14', 'Fictional classroom decision record: manufacturing change accepted.'),
(23, 23, 'Cleared', '2024-02-28', 'Fictional classroom decision record: diagnostic device cleared.'),
(24, 24, 'Cleared', '2024-10-21', 'Fictional classroom decision record: screening device cleared.'),
(25, 25, 'Pending', '2024-06-10', 'Fictional status snapshot: diagnostic panel remains under review.'),
(26, 26, 'Closed', '2024-06-25', 'Fictional classroom decision record: submission closed.'),
(27, 27, 'Accepted', '2022-02-14', 'Fictional classroom decision record: application accepted.'),
(28, 28, 'Accepted', '2023-08-16', 'Fictional classroom decision record: manufacturing change accepted.'),
(29, 29, 'Pending', '2022-03-11', 'Fictional status snapshot: device notification review remains pending.'),
(30, 30, 'Accepted', '2022-05-20', 'Fictional classroom decision record: manufacturing change accepted.');

-- 6. Safety_Event: 30 rows
INSERT INTO `safety_event`
(`EventID`, `ProductID`, `EventDate`, `EventType`, `Severity`, `Description`, `ReportSource`, `SourceReportID`) VALUES
(1, 1, '2023-01-12', 'Reported Reaction', 'Moderate', 'Fictional report of dizziness after use; causality not established.', 'Mock Consumer Report', 'MOCK-AE-001'),
(2, 2, '2023-03-04', 'Medication Error', 'Mild', 'Fictional report describing confusion about package directions.', 'Mock Consumer Report', 'MOCK-AE-002'),
(3, 3, '2023-05-21', 'Device Malfunction', 'Moderate', 'Fictional monitor intermittently displayed an error code.', 'Mock Clinic Report', 'MOCK-AE-003'),
(4, 4, '2023-07-09', 'Test Performance Issue', 'Moderate', 'Fictional user reported an unclear test result.', 'Mock Consumer Report', 'MOCK-AE-004'),
(5, 5, '2024-01-18', 'Skin Irritation', 'Mild', 'Fictional report of temporary skin irritation.', 'Mock Consumer Report', 'MOCK-AE-005'),
(6, 6, '2022-02-11', 'Product Quality Complaint', 'Mild', 'Fictional report about an unusual taste.', 'Mock Dental Office', 'MOCK-AE-006'),
(7, 7, '2023-11-02', 'Reported Reaction', 'Mild', 'Fictional report of temporary eye discomfort.', 'Mock Consumer Report', 'MOCK-AE-007'),
(8, 8, '2022-06-27', 'Device Malfunction', 'Moderate', 'Fictional report that the inhaler counter did not advance.', 'Mock Clinic Report', 'MOCK-AE-008'),
(9, 9, '2025-03-16', 'Reported Reaction', 'Serious', 'Fictional report of a reaction requiring medical evaluation; causality not established.', 'Mock Clinic Report', 'MOCK-AE-009'),
(10, 10, '2023-09-13', 'Product Quality Complaint', 'Mild', 'Fictional report of a damaged container seal.', 'Mock Consumer Report', 'MOCK-AE-010'),
(11, 11, '2021-01-29', 'Packaging Issue', 'Moderate', 'Fictional report of a torn outer package.', 'Mock Hospital Report', 'MOCK-AE-011'),
(12, 12, '2020-02-18', 'Laboratory Performance Issue', 'Moderate', 'Fictional report of inconsistent control readings.', 'Mock Laboratory Report', 'MOCK-AE-012'),
(13, 13, '2024-06-04', 'Device Malfunction', 'Moderate', 'Fictional patch stopped transmitting for a short period.', 'Mock Clinic Report', 'MOCK-AE-013'),
(14, 14, '2024-02-22', 'Product Quality Complaint', 'Mild', 'Fictional report of dressing adhesive lifting early.', 'Mock Hospital Report', 'MOCK-AE-014'),
(15, 15, '2019-07-30', 'Device Malfunction', 'Serious', 'Fictional report of a loose locking mechanism; injury was not confirmed.', 'Mock Consumer Report', 'MOCK-AE-015'),
(16, 16, '2024-05-12', 'Skin Irritation', 'Moderate', 'Fictional report of localized irritation after repeated use; causality not established.', 'Mock Consumer Report', 'MOCK-AE-016'),
(17, 16, '2025-01-08', 'Product Quality Complaint', 'Mild', 'Fictional report describing inconsistent cream texture across containers.', 'Mock Pharmacy Report', 'MOCK-AE-017'),
(18, 17, '2023-06-04', 'Medication Error', 'Mild', 'Fictional report describing confusion about the recommended application amount.', 'Mock Consumer Report', 'MOCK-AE-018'),
(19, 19, '2024-02-14', 'Device Malfunction', 'Moderate', 'Fictional report of intermittent signal loss during monitoring.', 'Mock Clinic Report', 'MOCK-AE-019'),
(20, 19, '2024-11-03', 'Inaccurate Reading', 'Serious', 'Fictional report of a reading discrepancy that prompted clinical reassessment; causality not established.', 'Mock Hospital Report', 'MOCK-AE-020'),
(21, 19, '2025-07-19', 'Device Malfunction', 'Moderate', 'Fictional report of unexpected device restart during use.', 'Mock Consumer Report', 'MOCK-AE-021'),
(22, 21, '2024-09-16', 'Device Malfunction', 'Moderate', 'Fictional report of temporary interruption in wireless transmission.', 'Mock Clinic Report', 'MOCK-AE-022'),
(23, 22, '2024-02-07', 'Connectivity Issue', 'Mild', 'Fictional report of intermittent connection between the hub and a monitoring patch.', 'Mock Consumer Report', 'MOCK-AE-023'),
(24, 22, '2025-03-22', 'Product Quality Complaint', 'Mild', 'Fictional report of an overheating warning during charging; no injury reported.', 'Mock Consumer Report', 'MOCK-AE-024'),
(25, 25, '2024-01-26', 'Test Performance Issue', 'Moderate', 'Fictional report of an inconclusive result requiring repeat testing.', 'Mock Laboratory Report', 'MOCK-AE-025'),
(26, 25, '2025-02-11', 'Test Performance Issue', 'Mild', 'Fictional report of a damaged test cartridge discovered before use.', 'Mock Clinic Report', 'MOCK-AE-026'),
(27, 28, '2024-04-09', 'Skin Irritation', 'Mild', 'Fictional report of temporary redness after application; causality not established.', 'Mock Consumer Report', 'MOCK-AE-027'),
(28, 29, '2022-02-08', 'Packaging Issue', 'Moderate', 'Fictional report of a compromised sterile barrier in one package.', 'Mock Hospital Report', 'MOCK-AE-028'),
(29, 29, '2023-06-17', 'Product Quality Complaint', 'Moderate', 'Fictional report of inconsistent closure-kit component dimensions.', 'Mock Surgical Center', 'MOCK-AE-029'),
(30, 29, '2024-08-05', 'Device Malfunction', 'Serious', 'Fictional report of a component failure during simulated use; no patient injury reported.', 'Mock Hospital Report', 'MOCK-AE-030');

-- 7. Recall: 20 rows
INSERT INTO `recall`
(`RecallID`, `ProductID`, `RecallDate`, `RecallClass`, `RecallReason`, `RecallStatus`, `ResolutionDate`) VALUES
(1, 1, '2023-02-01', 'Class II', 'Fictional packaging-label mismatch.', 'Resolved', '2023-03-10'),
(2, 2, '2023-04-12', 'Class III', 'Fictional lot-level packaging defect with low expected risk.', 'Resolved', '2023-05-02'),
(3, 3, '2023-06-05', 'Class II', 'Fictional monitor firmware display issue.', 'Resolved', '2023-08-01'),
(4, 4, '2023-08-14', 'Class II', 'Fictional test-kit instructions were incomplete.', 'Resolved', '2023-09-22'),
(5, 5, '2024-02-20', 'Class II', 'Fictional batch failed an internal quality specification.', 'Open', NULL),
(6, 6, '2022-03-15', 'Class III', 'Fictional labeling print defect.', 'Resolved', '2022-04-04'),
(7, 7, '2024-01-08', 'Class II', 'Fictional bottle seal integrity concern.', 'Resolved', '2024-02-17'),
(8, 8, '2022-08-03', 'Class II', 'Fictional actuator component may stick.', 'Resolved', '2022-10-12'),
(9, 9, '2025-04-02', 'Class I', 'Fictional scenario involving a potentially serious quality defect.', 'Open', NULL),
(10, 10, '2023-10-01', 'Class III', 'Fictional container labeling discrepancy.', 'Resolved', '2023-10-28'),
(11, 11, '2021-02-16', 'Class II', 'Fictional sterile-barrier packaging concern.', 'Resolved', '2021-04-09'),
(12, 12, '2020-03-12', 'Class II', 'Fictional reagent stability issue.', 'Resolved', '2020-05-30'),
(13, 13, '2024-07-11', 'Class II', 'Fictional wearable sensor may provide intermittent readings.', 'Open', NULL),
(14, 14, '2024-03-05', 'Class III', 'Fictional packaging insert was omitted from some units.', 'Resolved', '2024-04-01'),
(15, 15, '2019-08-20', 'Class II', 'Fictional walker locking mechanism requires inspection.', 'Resolved', '2019-10-15'),
(16, 16, '2025-02-03', 'Class II', 'Fictional lot-level consistency issue involving product texture.', 'Open', NULL),
(17, 19, '2025-08-14', 'Class I', 'Fictional recall scenario involving a monitoring accuracy defect requiring prompt action.', 'Open', NULL),
(18, 21, '2025-01-20', 'Class II', 'Fictional wireless transmission issue affecting a limited production lot.', 'Resolved', '2025-04-18'),
(19, 27, '2023-01-12', 'Class III', 'Fictional packaging insert discrepancy with low expected risk.', 'Resolved', '2023-02-09'),
(20, 29, '2024-09-10', 'Class II', 'Fictional sterile-barrier and component consistency concerns.', 'Open', NULL);

COMMIT;

-- Verification: expected totals after running this script once:
-- product_category = 15, manufacturer = 19, product = 30,
-- regulatory_submission = 30, regulatory_decision = 30,
-- safety_event = 30, recall = 20.
SELECT 'product_category' AS TableName, COUNT(*) AS RecordCount FROM `product_category`
UNION ALL SELECT 'manufacturer', COUNT(*) FROM `manufacturer`
UNION ALL SELECT 'product', COUNT(*) FROM `product`
UNION ALL SELECT 'regulatory_submission', COUNT(*) FROM `regulatory_submission`
UNION ALL SELECT 'regulatory_decision', COUNT(*) FROM `regulatory_decision`
UNION ALL SELECT 'safety_event', COUNT(*) FROM `safety_event`
UNION ALL SELECT 'recall', COUNT(*) FROM `recall`;

-- Product-level distribution: useful for confirming that zero, one, and
-- multiple safety-event / recall relationships are represented.
SELECT
    p.ProductID,
    p.ProductName,
    m.ManufacturerName,
    COUNT(DISTINCT se.EventID) AS SafetyEventCount,
    COUNT(DISTINCT r.RecallID) AS RecallCount
FROM `product` AS p
JOIN `manufacturer` AS m
    ON p.ManufacturerID = m.ManufacturerID
LEFT JOIN `safety_event` AS se
    ON p.ProductID = se.ProductID
LEFT JOIN `recall` AS r
    ON p.ProductID = r.ProductID
GROUP BY p.ProductID, p.ProductName, m.ManufacturerName
ORDER BY p.ProductID;
