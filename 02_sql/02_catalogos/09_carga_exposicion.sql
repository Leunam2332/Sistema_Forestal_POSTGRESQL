INSERT INTO catalogos.exposicion
(clave_exposicion, descripcion)
VALUES

('N', 'Norte'),
('NE', 'Noreste'),
('E', 'Este'),
('SE', 'Sureste'),
('S', 'Sur'),
('SO', 'Suroeste'),
('O', 'Oeste'),
('NO', 'Noroeste'),
('PL', 'Plano')
ON CONFLICT DO NOTHING;