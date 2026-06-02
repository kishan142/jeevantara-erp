INSERT INTO roles(code,name) VALUES
('OWNER','Owner'),('EA','Executive Assistant'),('FO','Front Office'),('HK','Housekeeping'),('IMS','Store/IMS')
ON CONFLICT DO NOTHING;

INSERT INTO departments(code,name) VALUES
('FRONT_OFFICE','Front Office'),('HOUSEKEEPING','Housekeeping'),('KITCHEN','Kitchen'),('IMS','Store & IMS'),('MAINT','Maintenance')
ON CONFLICT DO NOTHING;
